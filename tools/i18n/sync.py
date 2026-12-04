#!/usr/bin/env python3
"""Met les tables data/lang/<code>.json en phase avec les textes du jeu (après avoir ajouté ou changé des textes français).

  - les textes nouveaux sont ajoutés avec une traduction vide (check.py les signale : il suffit de les remplir) ;
  - les textes qui n'existent plus sont retirés ;
  - l'ordre est celui d'apparition des textes dans le code et les données (les textes voisins restent voisins).

La section « voice » de chaque table (textes lus par la radio, voir tools/audio/make_voices.py) n'est jamais touchée ici : elle ne
vient pas du code mais de data/radio_script.json, et check.py la contrôle.

Usage : python3 tools/i18n/sync.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import extract  # noqa: E402

LANGS = ["en", "es", "ru", "de"]
FORMS = {"en": 2, "es": 2, "ru": 3, "de": 2}


def main():
    entries, _ = extract.collect()
    for lang in LANGS:
        path = extract.ROOT / "data" / "lang" / ("%s.json" % lang)
        old = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
        ot, on, voice = old.get("t", {}), old.get("n", {}), old.get("voice")
        t, n = {}, {}
        added = 0
        for e in entries:
            if e["plural"] is None:
                if e["key"] not in ot:
                    added += 1
                t[e["key"]] = ot.get(e["key"], "")
            else:
                if e["key"] not in on:
                    added += 1
                n[e["key"]] = on.get(e["key"], [""] * FORMS[lang])
        removed = len(set(ot) - set(t)) + len(set(on) - set(n))
        with path.open("w", encoding="utf-8") as f:
            f.write('{\n "t": {\n')
            f.write(",\n".join("  %s: %s" % (json.dumps(k, ensure_ascii=False), json.dumps(v, ensure_ascii=False)) for k, v in t.items()))
            f.write('\n },\n "n": {\n')
            f.write(",\n".join("  %s: %s" % (json.dumps(k, ensure_ascii=False), json.dumps(v, ensure_ascii=False)) for k, v in n.items()))
            f.write("\n }")
            if voice is not None:
                f.write(',\n "voice": {\n  "pron": %s,\n  "tts": {\n' % json.dumps(voice.get("pron", {}), ensure_ascii=False))
                f.write(",\n".join("   %s: %s" % (json.dumps(k, ensure_ascii=False), json.dumps(v, ensure_ascii=False))
                                   for k, v in voice.get("tts", {}).items()))
                f.write("\n  }\n }")
            f.write("\n}\n")
        print("%s : %d textes, %d ajoutés (à traduire), %d retirés" % (lang, len(t) + len(n), added, removed))


if __name__ == "__main__":
    main()
