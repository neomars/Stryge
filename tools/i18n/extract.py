#!/usr/bin/env python3
"""Textes à traduire du jeu : la liste des clés (textes français) que les tables data/lang/<code>.json doivent contenir.

Le texte français est la clé de la traduction (voir scripts/core/lang.gd). Les clés viennent de :
  - scripts/**/*.gd : Lang.t("texte") et Lang.n("singulier", "pluriel", n) (le premier argument doit être un littéral) ;
    les déclarations const marquées par le commentaire « # i18n » (tables de textes affichés plus tard par Lang.t(valeur)) ;
  - data/*.json : les valeurs texte des clés citées dans data/lang/schema.json, et les phrases de data/radio_script.json
    (la partie affichée de chaque « voix|texte »).

Usage : python3 tools/i18n/extract.py [--json]      (sans option : un résumé ; --json : la liste complète)
Utilisé par check.py et sync.py ; importable : extract.collect() rend (entrées, avertissements).
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "scripts"
DATA = ROOT / "data"

ACCENT = re.compile(r"[àâäçéèêëîïôöùûüÿœæÀÂÄÇÉÈÊËÎÏÔÖÙÛÜŸŒÆ«»…—–’°×]")
IDENT = re.compile(r"^[a-z0-9_./:#@%\-\[\]\{\}\+\*=<>,;|!?&()\\ ]*$")
ALLCAPS = re.compile(r"^[A-Z0-9_ ]+$")


def is_text(s):
    """Le littéral ressemble-t-il à un texte affiché (et non à un identifiant, un chemin, une clé) ?"""
    t = s.strip()
    if len(t) < 2 or not re.search(r"[A-Za-zÀ-ÿ]{2,}", t):
        return False
    if t.startswith(("res://", "user://", "http", "#")) and " " not in t:
        return False
    if ALLCAPS.match(t) and " " not in t and "_" in t:
        return False
    if ACCENT.search(t):
        return True
    if IDENT.match(t) and " " not in t:
        return False
    return " " in t or t[0].isupper()


ESC = {"n": "\n", "t": "\t", "r": "\r", "\\": "\\", '"': '"', "'": "'"}


def unescape(raw):
    out, i = [], 0
    while i < len(raw):
        c = raw[i]
        if c == "\\" and i + 1 < len(raw):
            d = raw[i + 1]
            if d in ESC:
                out.append(ESC[d])
                i += 2
                continue
            if d == "u" and i + 5 < len(raw) + 0 and re.fullmatch(r"[0-9a-fA-F]{4}", raw[i + 2:i + 6]):
                out.append(chr(int(raw[i + 2:i + 6], 16)))
                i += 6
                continue
        out.append(c)
        i += 1
    return "".join(out)


def tokens(src):
    """Découpe un script en littéraux de texte (début, fin, contenu brut, ligne) ; commentaires ignorés, triple guillemets sautés."""
    i, n, line = 0, len(src), 1
    out = []
    while i < n:
        c = src[i]
        if c == "\n":
            line += 1
            i += 1
        elif c == "#":
            while i < n and src[i] != "\n":
                i += 1
        elif c in "\"'":
            if src.startswith(c * 3, i):
                j = src.find(c * 3, i + 3)
                j = n if j < 0 else j
                line += src.count("\n", i, j)
                i = j + 3
                continue
            j = i + 1
            while j < n and src[j] != c:
                if src[j] == "\\" and j + 1 < n:
                    j += 2
                    continue
                if src[j] == "\n":
                    break
                j += 1
            out.append((i, j + 1, src[i + 1:j], line))
            i = j + 1
        else:
            i += 1
    return out


def mask_comments(src):
    """Le script où chaque commentaire est remplacé par des espaces (les littéraux de texte restent)."""
    out = list(src)
    i, n = 0, len(src)
    while i < n:
        c = src[i]
        if c == "#":
            j = i
            while j < n and src[j] != "\n":
                out[j] = " "
                j += 1
            i = j
        elif c in "\"'":
            if src.startswith(c * 3, i):
                j = src.find(c * 3, i + 3)
                i = (n if j < 0 else j + 3)
                continue
            j = i + 1
            while j < n and src[j] != c:
                if src[j] == "\\" and j + 1 < n:
                    j += 2
                    continue
                if src[j] == "\n":
                    break
                j += 1
            i = j + 1
        else:
            i += 1
    return "".join(out)


CALL = re.compile(r"\bLang\.(t|n)\(\s*")


def script_entries(path, entries, warnings):
    src = path.read_text(encoding="utf-8")
    masked = mask_comments(src)
    lits = {a: (b, raw, ln) for (a, b, raw, ln) in tokens(src)}
    rel = str(path.relative_to(ROOT))
    for m in CALL.finditer(masked):
        kind, p = m.group(1), m.end()
        ln = src.count("\n", 0, m.start()) + 1
        if p not in lits:
            warnings.append("%s:%d  Lang.%s( avec un argument qui n'est pas un littéral (texte venu des données ?)" % (rel, ln, kind))
            continue
        end, raw, _ = lits[p]
        first = unescape(raw)
        plural = None
        if kind == "n":
            q = re.compile(r"\s*,\s*").match(masked, end)
            if not q or q.end() not in lits:
                warnings.append("%s:%d  Lang.n( : le pluriel doit être un littéral" % (rel, ln))
                continue
            plural = unescape(lits[q.end()][1])
        add(entries, first, plural, "%s:%d" % (rel, ln))
    # const marquées « # i18n » : tous les littéraux de texte de la déclaration
    lines = src.split("\n")
    starts = [0]
    for s in lines[:-1]:
        starts.append(starts[-1] + len(s) + 1)
    for idx, l in enumerate(lines):
        if re.match(r"^\s*const\s", l) and re.search(r"#\s*i18n\s*$", l):
            depth, j = 0, idx
            while j < len(lines):
                code = re.sub(r"\"(\\.|[^\"\\])*\"|'(\\.|[^'\\])*'", '""', lines[j].split("#")[0] if j == idx else lines[j])
                depth += code.count("[") + code.count("{") + code.count("(") - code.count("]") - code.count("}") - code.count(")")
                if depth <= 0:
                    break
                j += 1
            lo, hi = starts[idx], starts[min(j, len(lines) - 1)] + len(lines[min(j, len(lines) - 1)])
            for (a, b, raw, lno) in tokens(src):
                if lo <= a < hi and is_text(raw):
                    add(entries, unescape(raw), None, "%s:%d" % (rel, lno))


def add(entries, key, plural, where):
    e = entries.get(key)
    if e is None:
        entries[key] = {"key": key, "plural": plural, "where": [where]}
        return
    if plural is not None:
        if e["plural"] is None:
            e["plural"] = plural
    e["where"].append(where)


def walk(node, keys, out):
    """Même parcours que Lang._walk : valeurs texte des clés citées (et textes des tableaux sous ces clés)."""
    if isinstance(node, dict):
        for k, v in node.items():
            if isinstance(v, str):
                if k in keys:
                    out.append(v)
            elif isinstance(v, list):
                if k in keys:
                    out.extend(x for x in v if isinstance(x, str))
                walk(v, keys, out)
            elif isinstance(v, dict):
                walk(v, keys, out)
    elif isinstance(node, list):
        for e in node:
            if isinstance(e, (dict, list)):
                walk(e, keys, out)


def data_entries(entries, warnings):
    schema = json.loads((DATA / "lang" / "schema.json").read_text(encoding="utf-8"))
    for kind, keys in schema.items():
        if kind.startswith("_"):
            continue
        files = sorted(DATA.glob("mission_*.json")) if kind == "mission" else [DATA / (kind + ".json")]
        for f in files:
            if not f.exists():
                warnings.append("data/lang/schema.json cite %s, absent" % f.name)
                continue
            j = json.loads(f.read_text(encoding="utf-8"))
            found = []
            walk(j, keys, found)
            for s in found:
                if s.strip():
                    add(entries, s, None, "data/" + f.name)
            if kind == "radio_script":
                for ev, evd in (j.get("events") or {}).items():
                    for variant in evd.get("variants", []):
                        for line in variant:
                            for atom in line.get("say", []):
                                if atom.startswith("{") and atom.endswith("}"):
                                    continue
                                parts = atom.split("|")
                                add(entries, parts[1] if len(parts) > 1 else parts[0], None, "data/radio_script.json:" + ev)


def collect():
    """(entrées dans l'ordre d'apparition, avertissements). Une entrée : {key, plural (ou None), where [...]}."""
    entries, warnings = {}, []
    for p in sorted(SCRIPTS.rglob("*.gd")):
        rel = p.relative_to(ROOT).as_posix()
        if rel.startswith("scripts/dev/") or rel == "scripts/core/lang.gd":
            continue
        script_entries(p, entries, warnings)
    data_entries(entries, warnings)
    return list(entries.values()), warnings


if __name__ == "__main__":
    ents, warns = collect()
    if "--json" in sys.argv:
        json.dump(ents, sys.stdout, ensure_ascii=False, indent=1)
        print()
    else:
        n_plural = sum(1 for e in ents if e["plural"] is not None)
        n_data = sum(1 for e in ents if all(w.startswith("data/") for w in e["where"]))
        print("%d textes à traduire (%d avec pluriel, %d venus des seules données)" % (len(ents), n_plural, n_data))
        if "-v" in sys.argv:
            for w in warns:
                print("avertissement :", w)
