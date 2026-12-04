"""Nombres entiers en toutes lettres pour la synthèse vocale de la radio (0..9999) : français, anglais, espagnol, russe, allemand.

Chaque fonction rend le texte tel qu'il doit être lu à voix haute (orthographe soignée, mais seule la prononciation compte).
Les drapeaux servent aux accords que le script radio demande :
  es_words(n, fem=True)      « veintiuna », « treinta y una » (devant un nom féminin : « oleada veintiuna »)
  es_words(n, apocope=True)  « veintiún », « treinta y un » (devant un nom masculin : « veintiún civiles »)
  ru_words(n, fem=True)      « одна », « две » (nom féminin)
Les nombres de la radio ne dépassent pas 2500 ; au-delà, les fonctions restent justes jusqu'à 9999.

Contrôle : python3 tools/audio/numwords.py  (compare avec la bibliothèque num2words si elle est installée)
"""

# ================================================================ français

_FR_U = ["zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix", "onze", "douze", "treize",
         "quatorze", "quinze", "seize", "dix-sept", "dix-huit", "dix-neuf"]
_FR_T = {2: "vingt", 3: "trente", 4: "quarante", 5: "cinquante", 6: "soixante"}


def fr_words(n):
    """Entier 0..9999 en français."""
    if n < 20:
        return _FR_U[n]
    if n < 70:
        t, u = divmod(n, 10)
        if u == 0:
            return _FR_T[t]
        return _FR_T[t] + (" et un" if u == 1 else "-" + _FR_U[u])
    if n < 80:
        return "soixante" + (" et " if n == 71 else "-") + _FR_U[n - 60]
    if n < 100:
        r = n - 80
        return "quatre-vingts" if r == 0 else "quatre-vingt-" + _FR_U[r]
    if n < 1000:
        c, r = divmod(n, 100)
        head = "cent" if c == 1 else _FR_U[c] + " cent" + ("s" if r == 0 else "")
        return head if r == 0 else head + " " + fr_words(r)
    m, r = divmod(n, 1000)
    head = "mille" if m == 1 else fr_words(m) + " mille"
    return head if r == 0 else head + " " + fr_words(r)


# ================================================================ anglais

_EN_U = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen",
         "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
_EN_T = {2: "twenty", 3: "thirty", 4: "forty", 5: "fifty", 6: "sixty", 7: "seventy", 8: "eighty", 9: "ninety"}


def en_words(n):
    """Entier 0..9999 en anglais américain (sans « and »)."""
    if n < 20:
        return _EN_U[n]
    if n < 100:
        t, u = divmod(n, 10)
        return _EN_T[t] + ("-" + _EN_U[u] if u else "")
    if n < 1000:
        h, r = divmod(n, 100)
        return _EN_U[h] + " hundred" + (" " + en_words(r) if r else "")
    th, r = divmod(n, 1000)
    return en_words(th) + " thousand" + (" " + en_words(r) if r else "")


# ================================================================ espagnol

_ES_U = ["cero", "uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez", "once", "doce", "trece",
         "catorce", "quince", "dieciséis", "diecisiete", "dieciocho", "diecinueve", "veinte", "veintiuno", "veintidós",
         "veintitrés", "veinticuatro", "veinticinco", "veintiséis", "veintisiete", "veintiocho", "veintinueve"]
_ES_T = {3: "treinta", 4: "cuarenta", 5: "cincuenta", 6: "sesenta", 7: "setenta", 8: "ochenta", 9: "noventa"}
_ES_H = {1: "ciento", 2: "doscientos", 3: "trescientos", 4: "cuatrocientos", 5: "quinientos", 6: "seiscientos",
         7: "setecientos", 8: "ochocientos", 9: "novecientos"}


def _es_one(w, fem, apocope):
    """« uno » en fin de nombre : « una » (féminin), « un » (devant un nom masculin)."""
    if w.endswith("uno"):
        if fem:
            return w[:-1] + "a"
        if apocope:
            return w[:-1] if w != "veintiuno" else "veintiún"
    return w


def es_words(n, fem=False, apocope=False):
    """Entier 0..9999 en espagnol."""
    if n < 30:
        return _es_one(_ES_U[n], fem, apocope)
    if n < 100:
        t, u = divmod(n, 10)
        return _ES_T[t] if u == 0 else _ES_T[t] + " y " + _es_one(_ES_U[u], fem, apocope)
    if n < 1000:
        if n == 100:
            return "cien"
        h, r = divmod(n, 100)
        head = _ES_H[h]
        if fem and h != 1:
            head = head[:-2] + "as"
        return head if r == 0 else head + " " + es_words(r, fem, apocope)
    th, r = divmod(n, 1000)
    head = "mil" if th == 1 else es_words(th, False, True) + " mil"
    return head if r == 0 else head + " " + es_words(r, fem, apocope)


# ================================================================ russe

_RU_U = ["ноль", "один", "два", "три", "четыре", "пять", "шесть", "семь", "восемь", "девять", "десять", "одиннадцать",
         "двенадцать", "тринадцать", "четырнадцать", "пятнадцать", "шестнадцать", "семнадцать", "восемнадцать", "девятнадцать"]
_RU_T = {2: "двадцать", 3: "тридцать", 4: "сорок", 5: "пятьдесят", 6: "шестьдесят", 7: "семьдесят", 8: "восемьдесят", 9: "девяносто"}
_RU_H = {1: "сто", 2: "двести", 3: "триста", 4: "четыреста", 5: "пятьсот", 6: "шестьсот", 7: "семьсот", 8: "восемьсот", 9: "девятьсот"}


def _ru_small(n, fem):
    """0..99, avec « одна / две » si fem."""
    if n < 20:
        if fem and n == 1:
            return "одна"
        if fem and n == 2:
            return "две"
        return _RU_U[n]
    t, u = divmod(n, 10)
    return _RU_T[t] if u == 0 else _RU_T[t] + " " + _ru_small(u, fem)


def ru_words(n, fem=False):
    """Entier 0..9999 en russe, au nominatif (masculin, ou féminin si fem)."""
    if n < 100:
        return _ru_small(n, fem)
    if n < 1000:
        h, r = divmod(n, 100)
        return _RU_H[h] if r == 0 else _RU_H[h] + " " + _ru_small(r, fem)
    th, r = divmod(n, 1000)
    if th == 1:
        head = "тысяча"
    else:
        noun = "тысячи" if th % 10 in (2, 3, 4) and th % 100 not in (12, 13, 14) else "тысяч"
        head = _ru_small(th, True) + " " + noun
    return head if r == 0 else head + " " + ru_words(r, fem)


# ================================================================ allemand

_DE_U = ["null", "eins", "zwei", "drei", "vier", "fünf", "sechs", "sieben", "acht", "neun", "zehn", "elf", "zwölf", "dreizehn",
         "vierzehn", "fünfzehn", "sechzehn", "siebzehn", "achtzehn", "neunzehn"]
_DE_T = {2: "zwanzig", 3: "dreißig", 4: "vierzig", 5: "fünfzig", 6: "sechzig", 7: "siebzig", 8: "achtzig", 9: "neunzig"}


def de_words(n, ein=False):
    """Entier 0..9999 en allemand (« ein » au lieu de « eins » en fin de nombre si ein, devant un nom)."""
    if n < 20:
        return "ein" if (n == 1 and ein) else _DE_U[n]
    if n < 100:
        t, u = divmod(n, 10)
        return _DE_T[t] if u == 0 else ("ein" if u == 1 else _DE_U[u]) + "und" + _DE_T[t]
    if n < 1000:
        h, r = divmod(n, 100)
        head = "hundert" if h == 1 else _DE_U[h] + "hundert"
        return head if r == 0 else head + de_words(r, ein)
    if 1100 <= n < 2000 and n % 100 == 0:
        return de_words(n // 100) + "hundert"                    # « elfhundert » (comme à l'oral), pas « tausendeinhundert »
    th, r = divmod(n, 1000)
    head = "tausend" if th == 1 else de_words(th, True) + "tausend"
    return head if r == 0 else head + de_words(r, ein)


WORDS = {"fr": fr_words, "en": en_words, "es": es_words, "ru": ru_words, "de": de_words}


# ================================================================ contrôle

if __name__ == "__main__":
    import sys
    sample = [0, 1, 2, 5, 11, 12, 16, 21, 22, 25, 30, 41, 60, 71, 99, 100, 101, 105, 110, 180, 200, 300, 500, 900, 1000, 1100,
              1500, 2000, 2100, 2400, 2500]
    for lg, fn in WORDS.items():
        print(lg, [fn(n) for n in (1, 21, 100, 1100, 2500)])
    try:
        from num2words import num2words
    except ImportError:
        print("(num2words absent : comparaison ignorée)")
        sys.exit(0)
    bad = 0
    for lg, fn in WORDS.items():
        for n in list(range(0, 130)) + list(range(130, 2600, 10)) + sample:
            a = fn(n)
            b = num2words(n, lang=lg)
            norm = lambda s: s.replace("-", " ").replace(" and ", " ").replace(",", "").replace(" ", "").lower()
            if lg == "es" and n < 30:
                b = b.replace("ó", "ó")
            if norm(a) != norm(b):
                bad += 1
                if bad < 40:
                    print("  écart", lg, n, repr(a), "|", repr(b))
    print("écarts avec num2words :", bad)
