"""Textes lus à voix haute par la radio, dans chaque langue (sans dépendance : utilisé par make_voices.py et tools/i18n/check.py).

Le script data/radio_script.json est écrit en français : chaque réplique est une suite d'« atomes » (phrases courtes « texte lu|texte
affiché », ou valeurs de slots : distance, direction, effectif...). Une banque de voix contient un clip par atome ; les clés sont
celles du texte français (« base|Nouveau groupe d'infectés. ») : une même clé désigne la même phrase dans les cinq banques.

Dans les autres langues, le texte lu vient de data/lang/<code>.json :
  - la traduction du texte affiché (clé « t »), avec les corrections de prononciation « voice.pron » (mot -> graphie lue) ;
  - sauf si « voice.tts » donne le texte lu (clé : le texte français lu) : nombres en lettres, gabarits des nombres ;
  - les nombres des slots sont écrits en toutes lettres par numwords.py, accordés comme le gabarit l'exige (SLOT_FORMS).
"""
import json
import re

from numwords import WORDS, fr_words

# Accord des nombres devant le nom que le gabarit leur donne (espagnol : « veintiún civiles », « oleada veintiuna »).
SLOT_FORMS = {"fr": {}, "en": {}, "es": {"n": "apocope", "civ": "apocope", "wave": "fem"}, "ru": {}, "de": {}}
LATIN = re.compile(r"[A-Za-zÀ-ÿ]")
CYRILLIC = re.compile(r"[А-Яа-яЁё]")


def slot_values(sl):
    if "values" in sl:
        return list(range(len(sl["values"])))
    lo, hi, st = sl["range"]
    return list(range(lo, hi + 1, st))


class Texts:
    """Textes lus à voix haute dans une langue. Le français vient du script ; les autres langues, de data/lang/<code>.json :
    traduction du texte affiché (clé : le texte français affiché), sauf entrée dans « voice.tts » (clé : le texte français lu), le
    tout avec les corrections de prononciation « voice.pron » (mot du texte traduit -> graphie lue)."""

    def __init__(self, code, root, lenient=False):
        self.lenient = lenient
        self.code = code
        self.fr = code == "fr"
        self.words = WORDS[code]
        self.forms = SLOT_FORMS[code]
        self.problems = []         # mode « problems » : les manques sont notés ici au lieu de lever une exception
        self.t, self.tts, self.pron = {}, {}, {}
        if not self.fr:
            table = json.loads((root / "data" / "lang" / f"{code}.json").read_text(encoding="utf-8"))
            self.t = table["t"]
            self.tts = table.get("voice", {}).get("tts", {})
            self.pron = table.get("voice", {}).get("pron", {})

    def _say(self, s):
        for word, spoken in self.pron.items():
            s = re.sub(r"(?<!\w)%s(?!\w)" % re.escape(word), spoken, s)
        return s

    def atom(self, fr_tts, fr_shown):
        """Texte lu d'un atome « texte lu|texte affiché » du script."""
        if self.fr:
            return fr_tts
        if fr_tts in self.tts:
            return self.tts[fr_tts]
        if fr_shown not in self.t:
            return self._fail(KeyError(f"{self.code} : pas de traduction de {fr_shown!r}"), fr_tts)
        s = self._say(self.t[fr_shown])
        if re.search(r"\d", s):
            return self._fail(ValueError(f"{self.code} : chiffres dans le texte lu {s!r} (écrire le nombre en lettres dans voice.tts de {fr_tts!r})"), s)
        return s

    def number(self, name, val):
        """Nombre en lettres, accordé selon la forme que le gabarit de ce slot demande dans la langue."""
        form = self.forms.get(name, "")
        if self.code == "es":
            return self.words(val, fem=form == "fem", apocope=form == "apocope")
        return self.words(val)

    def slot(self, name, sl, val):
        """Texte lu pour la valeur val d'un slot (gabarit traduit, valeurs et nombres dans la langue)."""
        if "values" in sl:
            v = sl["values"][val]
            if self.fr:
                return sl["tts"].replace("{v}", v)
            return self._tpl(sl["tts"]).replace("{v}", self._say(self.t.get(v, v)))
        if val == 1 and "one" in sl:
            return self._tpl(sl["one"]["tts"])
        return self._tpl(sl["tts"]).replace("{w}", self.number(name, val) if not self.fr else fr_words(val))

    def _tpl(self, fr_tpl):
        if self.fr:
            return fr_tpl
        if fr_tpl not in self.tts:
            return self._fail(KeyError(f"{self.code} : gabarit lu {fr_tpl!r} absent de voice.tts"), fr_tpl)
        return self.tts[fr_tpl]

    def _fail(self, exc, fallback):
        if not self.lenient:
            raise exc
        self.problems.append(exc.args[0])
        return fallback


def collect_atoms(script, tx):
    """Dictionnaire clé -> (intervenant, texte lu). Les clés sont celles que scripts/core/radio.gd reconstruit."""
    atoms = {}
    for ev in script["events"].values():
        for variant in ev["variants"]:
            for line in variant:
                who = line["who"]
                for a in line["say"]:
                    m = re.fullmatch(r"\{(\w+)\}", a)
                    if m:
                        name = m.group(1)
                        sl = script["slots"][name]
                        for val in slot_values(sl):
                            atoms[f"{who}|{{{name}}}={val}"] = (who, tx.slot(name, sl, val))
                    else:
                        parts = a.split("|")
                        atoms[f"{who}|{parts[0]}"] = (who, tx.atom(parts[0], parts[1] if len(parts) > 1 else parts[0]))
    return atoms


def check_language(code, root):
    """Contrôle des textes lus d'une langue (hors français) : liste des problèmes (vide si tout est en ordre). Sert à tools/i18n/check.py."""
    script = json.loads((root / "data" / "radio_script.json").read_text(encoding="utf-8"))
    tx = Texts(code, root, lenient=True)
    atoms = collect_atoms(script, tx)
    out = list(tx.problems)
    for key, (who, text) in sorted(atoms.items()):
        if not text.strip():
            out.append(f"{code} : texte lu vide pour {key!r}")
        elif re.search(r"\d", text):
            out.append(f"{code} : chiffres dans le texte lu de {key!r} : {text!r} (écrire les nombres en lettres)")
        elif code == "ru" and LATIN.search(text):
            out.append(f"{code} : lettres latines dans le texte lu de {key!r} : {text!r} (écrire le nom en cyrillique, ou voice.pron)")
        elif code != "ru" and CYRILLIC.search(text):
            out.append(f"{code} : lettres cyrilliques dans le texte lu de {key!r} : {text!r}")
    # entrées de voice.tts qui ne servent plus : le texte français lu n'existe plus dans le script
    fr_texts = set()
    for ev in script["events"].values():
        for variant in ev["variants"]:
            for line in variant:
                for a in line["say"]:
                    if not re.fullmatch(r"\{\w+\}", a):
                        fr_texts.add(a.split("|")[0])
    for sl in script["slots"].values():
        fr_texts.add(sl["tts"])
        if "one" in sl:
            fr_texts.add(sl["one"]["tts"])
    for k in tx.tts:
        if k not in fr_texts:
            out.append(f"{code} : voice.tts contient un texte qui n'est plus dans le script : {k!r}")
    return out
