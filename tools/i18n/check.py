#!/usr/bin/env python3
"""Contrôle des traductions : data/lang/<code>.json contient exactement les textes du jeu, bien formés.

Vérifie, pour chaque langue (en, es, ru, de) :
  - le fichier est un JSON {"t": {...}, "n": {...}} (« t » : textes ; « n » : pluriels, une liste de formes par texte) ;
  - chaque texte français extrait par extract.py a une traduction non vide, et aucune clé en trop ne traîne ;
  - les formats % (%d, %s, %.1f, %03d...) sont les mêmes, dans le même ordre, que dans le texte français (GDScript ne les
    permute pas) ; les repères {c}, {e}, {v}... sont les mêmes ; les espaces de début et de fin et les retours à la ligne aussi ;
  - un pluriel a le bon nombre de formes (2, et 3 en russe), chacune avec les mêmes formats que le texte français ;
  - la section « voice » (textes lus par la radio, voir tools/audio/radio_text.py) : toutes les phrases du script ont un texte lu, sans
    chiffre ni lettre d'un autre alphabet, et « voice.tts » ne garde aucun texte qui a disparu du script.
Avertit (sans échouer) quand un texte français tout en majuscules n'a pas une traduction tout en majuscules.

Usage : python3 tools/i18n/check.py          (code de sortie 1 s'il y a des erreurs ; utilisé par la compilation GitHub)
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "audio"))
import extract  # noqa: E402
import radio_text  # noqa: E402

LANGS = ["en", "es", "ru", "de"]
FORMS = {"en": 2, "es": 2, "ru": 3, "de": 2}
SPEC = re.compile(r"%(?:[-+0#]*\d*(?:\.\d+)?[sdfxXoc]|%)")      # sans l'indicateur « espace » : « 60 % dans » est du texte, pas un format
TOKEN = re.compile(r"\{[a-z_]+\}")


def specs(s):
    """Formats % dans l'ordre (le %% littéral est ignoré)."""
    return [m for m in SPEC.findall(s) if m != "%%"]


def lead_trail(s):
    return (len(s) - len(s.lstrip(" \t")), len(s) - len(s.rstrip(" \t")))


def compare(src, tr, where, errors, warns):
    if specs(src) != specs(tr):
        errors.append("%s : formats %s au lieu de %s\n    fr : %s\n    tr : %s" % (where, specs(tr), specs(src), src, tr))
    if sorted(TOKEN.findall(src)) != sorted(TOKEN.findall(tr)):
        errors.append("%s : repères %s au lieu de %s\n    fr : %s\n    tr : %s" % (where, sorted(TOKEN.findall(tr)), sorted(TOKEN.findall(src)), src, tr))
    if lead_trail(src) != lead_trail(tr):
        errors.append("%s : espaces de début/fin différents\n    fr : %r\n    tr : %r" % (where, src, tr))
    if src.count("\n") != tr.count("\n"):
        errors.append("%s : %d retour(s) à la ligne au lieu de %d\n    fr : %r\n    tr : %r" % (where, tr.count("\n"), src.count("\n"), src, tr))
    letters = re.sub(r"[^A-Za-zÀ-ÿА-Яа-яЁё]", "", src)
    if len(letters) >= 3 and letters == letters.upper() and tr != tr.upper() and not re.fullmatch(r"[^A-Za-zА-Яа-я]*", tr):
        warns.append("%s : le français est en majuscules, pas la traduction : %r -> %r" % (where, src, tr))


def main():
    entries, _ = extract.collect()
    plain = {e["key"]: e for e in entries if e["plural"] is None}
    plural = {e["key"]: e for e in entries if e["plural"] is not None}
    errors, warns = [], []
    for lang in LANGS:
        path = extract.ROOT / "data" / "lang" / ("%s.json" % lang)
        if not path.exists():
            errors.append("%s : fichier absent" % path.relative_to(extract.ROOT))
            continue
        try:
            table = json.loads(path.read_text(encoding="utf-8"))
        except ValueError as ex:
            errors.append("%s : JSON illisible (%s)" % (path.name, ex))
            continue
        t, n = table.get("t"), table.get("n")
        if not isinstance(t, dict) or not isinstance(n, dict):
            errors.append("%s : il faut un objet avec « t » et « n »" % path.name)
            continue
        for key, e in plain.items():
            tr = t.get(key)
            where = "%s [%s]" % (lang, e["where"][0])
            if not isinstance(tr, str) or tr == "":
                errors.append("%s : traduction manquante de %r" % (where, key))
                continue
            compare(key, tr, where, errors, warns)
        for key in t:
            if key not in plain:
                errors.append("%s : clé en trop dans « t » : %r" % (lang, key))
        for key, e in plural.items():
            forms = n.get(key)
            where = "%s [%s]" % (lang, e["where"][0])
            if not isinstance(forms, list) or len(forms) != FORMS[lang] or not all(isinstance(f, str) and f != "" for f in forms):
                errors.append("%s : il faut %d formes non vides pour %r" % (where, FORMS[lang], key))
                continue
            for f in forms:
                compare(key, f, where, errors, warns)
            if specs(key) != specs(e["plural"]):
                errors.append("%s : le singulier et le pluriel français n'ont pas les mêmes formats : %r / %r" % (where, key, e["plural"]))
        for key in n:
            if key not in plural:
                errors.append("%s : clé en trop dans « n » : %r" % (lang, key))
        voice = table.get("voice")
        if not isinstance(voice, dict) or not isinstance(voice.get("pron"), dict) or not isinstance(voice.get("tts"), dict):
            errors.append("%s : il faut une section « voice » avec « pron » et « tts »" % path.name)
        else:
            if not all(isinstance(v, str) and v != "" for v in list(voice["tts"].values()) + list(voice["pron"].values())):
                errors.append("%s : voice.tts et voice.pron n'acceptent que des textes non vides" % path.name)
            else:
                for pb in radio_text.check_language(lang, extract.ROOT):
                    errors.append("%s [voice] %s" % (lang, pb))
    for w in warns[:40]:
        print("avertissement :", w)
    if len(warns) > 40:
        print("... et %d autres avertissements" % (len(warns) - 40))
    for e in errors[:80]:
        print("ERREUR :", e)
    if len(errors) > 80:
        print("... et %d autres erreurs" % (len(errors) - 80))
    print("%d textes (dont %d pluriels), %d langues, %d erreur(s), %d avertissement(s)" % (len(entries), len(plural), len(LANGS), len(errors), len(warns)))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
