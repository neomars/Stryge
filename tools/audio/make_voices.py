#!/usr/bin/env python3
"""Banques de voix radio de Stryge : synthèse vocale + effets « radio d'avion », une banque par langue (fr, en, es, ru, de).

Usage :  python3 tools/audio/make_voices.py [--lang fr,en,es,ru,de] [--models DOSSIER] [--out audio/radio]
                                            [--check DOSSIER_DE_CONTROLE] [--reuse] [--only TEXTE]

--redo CLÉ : avec --reuse, refait cette phrase (clé exacte, par exemple « base|Beau tir. ») ; répétable.
--reuse : la synthèse étant déterministe (une phrase donne toujours le même son), on ne synthétise que les phrases absentes de
la banque déjà présente dans <out>/<langue>/ ou dont le texte lu a changé. À éviter après un changement de voix, de profils
d'effets ou de réglages. Sans rien à synthétiser, les modèles Piper ne sont même pas chargés (utile pour reconvertir une banque).

1. lit data/radio_script.json (toutes les répliques des trois intervenants : station directrice « Lutèce »,
   radio de l'avion « Nocturne 2-1 », « Tireur ») et en déduit la liste des phrases courtes (« atomes »),
   y compris les valeurs de distance, de direction et d'effectif. Les clés d'une banque sont toujours celles du texte français
   (« base|Nouveau groupe d'infectés. ») : une même clé désigne la même phrase dans les cinq banques. Le texte lu vient du script
   en français ; dans les autres langues, des tables data/lang/<code>.json : traduction du texte affiché, sauf entrée dans
   « voice.tts » (texte lu écrit à la main : nombres en lettres, gabarits des nombres) ; « voice.pron » corrige la prononciation
   des noms propres (« Lutèce »). Les nombres sont lus en toutes lettres par tools/audio/numwords.py ;
2. synthétise chaque atome avec Piper (modèles de voix par langue, téléchargés au besoin, voir LANGS), de façon déterministe ; sur les
   phrases très courtes, Piper ajoute parfois un silence puis un marmonnement parasite : on essaie plusieurs prises, on garde la
   première dont la durée de parole est plausible et on coupe tout ce qui suit ;
3. rend les voix NON NATURELLES, comme sur une radio tactique chiffrée : changement de hauteur, vocodeur robotique,
   bande étroite, résonance de masque ou de haut-parleur, compression et saturation, peigne numérique, quantification,
   souffle, micro-coupures et craquements ;
4. écrit audio/radio/<langue>/voices.wav (PCM 8 bits, 8 kHz, mono) et voices.json (clé -> [début, longueur] en échantillons, plus le
   texte lu de chaque phrase). L'effet radio ajoute déjà un bruit de fond supérieur au bruit de quantification de 8 bits : le
   fichier est deux fois plus petit qu'en 16 bits sans perte audible.
Le jeu assemble les phrases à l'exécution (scripts/core/radio.gd), sans jamais relire de fichier par phrase.
"""
import argparse
import json
import os
import re
import sys
import tarfile
import unicodedata
import urllib.request
import zlib
from pathlib import Path

import numpy as np
from scipy import signal

import dsp
from numwords import WORDS, fr_words  # noqa: F401 (réexportés pour les scripts de mise au point)
from radio_text import SLOT_FORMS, Texts, collect_atoms, slot_values  # noqa: F401

RELEASE = "https://github.com/rhasspy/piper/releases/download/v0.0.2/"
SR_WORK = 16000     # cadence interne de traitement
SR_OUT = 8000       # cadence de la banque (bande téléphonique)
TARGET_DB = -19.0   # niveau RMS actif de chaque phrase (le jeu règle ensuite le niveau de bus)

# Langues du jeu et voix de chacune. « models » : clé de voix -> modèle Piper de la version v0.0.2 (modèle .onnx + .onnx.json, dans
# <models>/voice-<nom>/). « speakers » : pour chaque intervenant du script, la voix (clé de « models »), le locuteur (modèles à plusieurs
# voix), le changement de hauteur en demi-tons et le débit (>1 : plus vif). Le français prend ses réglages dans data/radio_script.json.
# « plausible » : durée de parole plausible d'une phrase de n phonèmes, de lo*n à hi*n + c secondes (mesurée sur la banque de la langue ;
# elle sert à repérer les prises ratées de Piper).
LANGS = {
    "fr": dict(models={"siwis": "fr-siwis-medium", "gilles": "fr-gilles-low"}, speakers=None, plausible=(0.045, 0.135, 0.15)),
    "en": dict(models={"libri": "en-us-libritts-high"}, plausible=(0.035, 0.11, 0.15),
               speakers={"base": dict(voice="libri", speaker_id=64, pitch_st=-1.0, rate=1.0),
                         "avion": dict(voice="libri", speaker_id=8, pitch_st=0.0, rate=1.0),
                         "tireur": dict(voice="libri", speaker_id=216, pitch_st=-3.0, rate=0.97)}),
    "es": dict(models={"carlfm": "es-carlfm-x-low"}, plausible=(0.040, 0.12, 0.15),
               speakers={"base": dict(voice="carlfm", pitch_st=2.0, rate=0.9),
                         "avion": dict(voice="carlfm", pitch_st=0.0, rate=1.12),
                         "tireur": dict(voice="carlfm", pitch_st=-3.8, rate=1.06)}),
    "ru": dict(models={"irina": "ru-irinia-medium"}, plausible=(0.045, 0.135, 0.15),
               speakers={"base": dict(voice="irina", pitch_st=-1.0, rate=1.1),
                         "avion": dict(voice="irina", pitch_st=-7.0, rate=1.1),
                         "tireur": dict(voice="irina", pitch_st=-10.0, rate=1.05)}),
    "de": dict(models={"eva": "de-eva_k-x-low", "thorsten": "de-thorsten-low"}, plausible=(0.040, 0.14, 0.30),
               speakers={"base": dict(voice="eva", pitch_st=-1.0, rate=1.12),
                         "avion": dict(voice="thorsten", pitch_st=0.0, rate=1.12),
                         "tireur": dict(voice="thorsten", pitch_st=-3.8, rate=1.06)}),
}

# Caractère de chaque radio. Valeurs choisies pour garder la voix compréhensible tout en la rendant « pas normale ».
PROFILES = {
    # Station directrice : liaison satellite lointaine, voix chiffrée très « codée »
    "base": dict(f0=172.0, wet=0.50, bands=22, hp=420, lp=2900, peak=(1700, 5.0, 1.2), comp=(-30.0, 6.0), drive=2.0, asym=0.10,
                 comb=(0.0024, 0.30), ring=None, wow=(0.0006, 2.3), bits=7, snr=27.0, drop=0.7, crackle=1.5),
    # Radio de l'avion : interphone de cockpit, voix médium nasillarde
    "avion": dict(f0=112.0, wet=0.40, bands=22, hp=330, lp=3100, peak=(1250, 6.0, 1.4), comp=(-30.0, 5.0), drive=2.6, asym=0.12,
                  comb=None, ring=None, wow=None, bits=8, snr=30.0, drop=0.25, crackle=0.8),
    # Tireur : voix grave, étouffée par le masque à oxygène, vibration de cellule
    "tireur": dict(f0=82.0, wet=0.32, bands=22, hp=220, lp=2500, peak=(650, 8.0, 1.1), comp=(-30.0, 5.0), drive=3.0, asym=0.15,
                   comb=(0.0007, 0.38), ring=(61.0, 0.20), wow=None, bits=8, snr=24.0, drop=0.12, crackle=0.5),
}


# ================================================================ synthèse Piper

def find_model(models_dir, name):
    for cand in (models_dir / name, models_dir / f"voice-{name}"):
        onnx = cand / f"{name}.onnx"
        if onnx.exists():
            return onnx
    models_dir.mkdir(parents=True, exist_ok=True)
    url = f"{RELEASE}voice-{name}.tar.gz"
    tgz = models_dir / f"voice-{name}.tar.gz"
    print(f"téléchargement de {url} …", flush=True)
    urllib.request.urlretrieve(url, tgz)
    with tarfile.open(tgz) as t:
        t.extractall(models_dir / f"voice-{name}", filter="data")
    tgz.unlink()
    return models_dir / f"voice-{name}" / f"{name}.onnx"


def _recompose_phonemes(voice):
    """eSpeak rend le « ç » de « ich » en deux caractères (c + cédille combinante U+0327) ; les modèles allemands ne connaissent que le
    caractère composé (« Missing phoneme from id map » : la cédille était perdue et « ich » devenait « ik »). On recompose."""
    idmap = voice.config.phoneme_id_map
    raw = voice.phonemize

    def phonemize(text):
        out = []
        for sentence in raw(text):
            fixed = []
            for ph in sentence:
                if fixed and ph not in idmap and unicodedata.combining(ph[0]):
                    whole = unicodedata.normalize("NFC", fixed[-1] + ph)
                    if len(whole) == 1 and whole in idmap:
                        fixed[-1] = whole
                        continue
                fixed.append(ph)
            out.append(fixed)
        return out

    voice.phonemize = phonemize


class Synth:
    """Voix Piper d'une langue (« models » de LANGS), chargées à la première phrase à synthétiser."""

    def __init__(self, models_dir, models):
        self.dir = models_dir
        self.names = models
        self.voices = {}
        self.SynthesisConfig = None

    def _voice(self, key):
        if key not in self.voices:
            try:
                from piper_tts import PiperVoice, SynthesisConfig
            except ImportError:
                from piper import PiperVoice, SynthesisConfig
            self.SynthesisConfig = SynthesisConfig
            onnx = find_model(self.dir, self.names[key])
            voice = PiperVoice.load(str(onnx), config_path=str(onnx) + ".json")
            _recompose_phonemes(voice)
            self.voices[key] = voice
        return self.voices[key]

    def say(self, voice, text, length_scale, seed, noise_scale=0.40, speaker_id=None):
        v = self._voice(voice)
        np.random.seed(seed)
        # noise_w_scale = 0 : durées déterministes (sinon les mots très courts partent parfois en marmonnement interminable)
        cfg = self.SynthesisConfig(length_scale=length_scale, noise_scale=noise_scale, noise_w_scale=0.0, speaker_id=speaker_id)
        parts, sr = [], None
        for ch in v.synthesize(text, syn_config=cfg):
            parts.append(ch.audio_float_array)
            parts.append(np.zeros(int(0.12 * ch.sample_rate)))
            sr = ch.sample_rate
        x = np.concatenate(parts[:-1]) if len(parts) > 1 else parts[0]
        return x.astype(np.float64), sr

    def n_phonemes(self, voice, text):
        """Nombre de phonèmes (sans accents toniques ni ponctuation) : sert à juger si une durée est plausible."""
        n = 0
        for sentence in self._voice(voice).phonemize(text):
            for p in "".join(sentence):
                if unicodedata.category(p).startswith("L") and p not in "ˈˌː":
                    n += 1
        return n


# ================================================================ effets

def vocoder(x, sr, f0, rng, nb, fmin=180.0, fmax=5200.0, noise_from=2600.0, env_hz=45.0, hiss=0.15):
    """Vocodeur à bandes : l'enveloppe de chaque bande de la voix module une porteuse monotone (dent de scie à f0,
    bruit pour les bandes aiguës) -> voix de robot / codec de radio chiffrée ; la hauteur naturelle disparaît."""
    n = len(x)
    drift = 1.0 + 0.012 * dsp.smooth(rng.standard_normal(n), sr, 0.08) * 6.0
    saw = 2.0 * ((np.cumsum(f0 * drift) / sr) % 1.0) - 1.0
    noise = rng.standard_normal(n)
    edges = np.geomspace(fmin, min(fmax, sr * 0.48), nb + 1)
    out = np.zeros(n)
    for k in range(nb):
        lo, hi = edges[k], edges[k + 1]
        sos = signal.butter(2, [lo, hi], "bandpass", fs=sr, output="sos")
        env = dsp.smooth(np.abs(signal.sosfilt(sos, x)), sr, 1.0 / (2.0 * np.pi * env_hz))
        car = noise if np.sqrt(lo * hi) > noise_from else saw * (1.0 - hiss) + noise * hiss
        cb = signal.sosfilt(sos, car)
        out += cb / (np.std(cb) + 1e-9) * env
    return out * (dsp.rms(x) / (dsp.rms(out) + 1e-12))


def comb(x, sr, delay, gain):
    d = max(int(round(delay * sr)), 1)
    y = x.copy()
    y[d:] += gain * x[:-d]
    return y / (1.0 + gain * 0.6)


def wow(x, sr, depth, rate, rng):
    t = np.arange(len(x)) / sr
    shift = depth * np.sin(2 * np.pi * rate * t + rng.uniform(0, 6.28))
    return np.interp(t + shift, t, x)


def dropouts(x, sr, rate_per_s, rng):
    """Micro-coupures de la liaison : 20-45 ms atténuées, jamais deux coups de suite, jamais sur les 12 premiers % ."""
    n = len(x)
    dur_s = n / sr
    k = rng.poisson(rate_per_s * dur_s)
    g = np.ones(n)
    last = -1.0
    for _ in range(min(int(k), 3)):
        d = rng.uniform(0.020, 0.045)
        t0 = rng.uniform(0.12 * dur_s, max(0.12 * dur_s + 1e-3, dur_s - d - 0.05))
        if t0 - last < 0.5:
            continue
        last = t0
        a, b = int(t0 * sr), int((t0 + d) * sr)
        g[a:b] = 0.06
        r = int(0.004 * sr)
        g[max(a - r, 0):a] = np.linspace(1.0, 0.06, a - max(a - r, 0))
        g[b:b + r] = np.linspace(0.06, 1.0, len(g[b:b + r]))
    return x * g


def crackles(x, sr, rate_per_s, rng, level):
    n = len(x)
    y = x.copy()
    for p in rng.integers(0, n, rng.poisson(rate_per_s * n / sr)):
        w = rng.standard_normal(int(rng.uniform(0.001, 0.004) * sr)) * rng.uniform(0.4, 1.0) * level
        k = min(len(w), n - p)
        y[p:p + k] += w[:k]
    return y


def process(x16, prof, rng, drops=True):
    """Chaîne d'effets complète à 16 kHz ; x16 = voix propre déjà recalée en hauteur (drops=False : pas de micro-coupures)."""
    x = dsp.hp(x16, 110, SR_WORK, 2)
    x = x / (dsp.rms(x) + 1e-12) * 0.1
    voc = vocoder(x, SR_WORK, prof["f0"], rng, prof["bands"])
    y = (1.0 - prof["wet"]) * x + prof["wet"] * voc
    y = dsp.hp(y, prof["hp"], SR_WORK, 2)
    y = dsp.lp(y, prof["lp"], SR_WORK, 4)
    f, g, q = prof["peak"]
    y = dsp.peaking(y, f, g, q, SR_WORK)
    if prof["comb"]:
        y = comb(y, SR_WORK, *prof["comb"])
    if prof["wow"]:
        y = wow(y, SR_WORK, prof["wow"][0], prof["wow"][1], rng)
    if prof["ring"]:
        rf, depth = prof["ring"]
        t = np.arange(len(y)) / SR_WORK
        y = y * (1.0 - depth + depth * np.sin(2 * np.pi * rf * t))
    y = dsp.compress(y, SR_WORK, prof["comp"][0], prof["comp"][1], 0.003, 0.06, makeup_db=12.0)
    y = dsp.soft_clip(y / (np.max(np.abs(y)) + 1e-9), prof["drive"], prof["asym"])
    y = dsp.bitcrush(y, prof["bits"], rng)
    # souffle de la liaison, calé sur le niveau actif de la voix
    act = dsp.active_rms(y, SR_WORK)
    nz = dsp.bp(rng.standard_normal(len(y)), 300, 3200, SR_WORK, 2)
    y = y + nz / (dsp.rms(nz) + 1e-12) * act * dsp.from_db(-prof["snr"])
    if drops:
        y = dropouts(y, SR_WORK, prof["drop"], rng)
    y = crackles(y, SR_WORK, prof["crackle"], rng, act * 0.9)
    y = dsp.hp(y, 260, SR_WORK, 2)
    return y


def active_runs(x, sr, floor_db=-34.0, frame=0.010):
    """Plages actives [début, fin[ en trames de 10 ms : la voix dépasse floor_db sous son maximum. Retourne (plages, trame)."""
    fr = int(frame * sr)
    m = len(x) // fr
    lv = np.sqrt(np.mean(x[: m * fr].reshape(m, fr) ** 2, axis=1) + 1e-18)
    act = lv > lv.max() * dsp.from_db(floor_db)
    runs, i = [], 0
    while i < m:
        if act[i]:
            j = i
            while j + 1 < m and act[j + 1]:
                j += 1
            runs.append([i, j + 1])
            i = j + 1
        else:
            i += 1
    return runs, fr


LONG_GAP_S = 1.4    # pause la plus longue qu'un modèle fait à une virgule, un deux-points... (0,9 s pour la voix russe)


def speech_bounds(x, sr, gap_ok, n_long=0, pre=0.020, post=0.050):
    """Début et fin (indices) de la phrase parlée, mesurés sur la voix propre : on suit les plages actives tant que le
    silence qui les sépare reste <= gap_ok, sauf n_long pauses (la ponctuation du texte : virgule, deux-points...) qui peuvent durer
    jusqu'à LONG_GAP_S ; ce qui vient après (silence, puis marmonnement parasite que Piper ajoute parfois derrière un mot isolé)
    est écarté."""
    runs, fr = active_runs(x, sr)
    first, last = runs[0]
    longs = 0
    for a, b in runs[1:]:
        gap = (a - last) * fr / sr
        if gap > gap_ok:
            if longs >= n_long or gap > LONG_GAP_S:
                break
            longs += 1
        last = b
    return max(int(first * fr - pre * sr), 0), min(int(last * fr + post * sr), len(x))


# Prises essayées, dans l'ordre, pour un texte court : (facteur de longueur, bruit, ponctuation finale forcée).
# Sur certains mots isolés (« J'engage. ») le point final déclenche le marmonnement, pas le point d'exclamation.
VARIANTS = [(1.00, 0.40, None), (1.00, 0.40, " !"), (1.12, 0.40, " !"), (0.90, 0.40, None), (1.00, 0.667, None)]
MARGINS_S = 0.070   # pre + post de speech_bounds


def plausible_speech(nph, k):
    """Durée (s) plausible de la parole pour nph phonèmes : k = (lo, hi, c), mesuré sur la banque de la langue (français : médiane
    0,085 s/phonème, p90 0,106)."""
    return k[0] * nph, k[1] * nph + k[2]


def clean_take(synth, spk, text, base_ls, f, seed, k):
    """Synthétise un texte, en cherchant pour les phrases courtes une prise sans défaut. Retourne
    (voix propre 16 kHz, début, fin, numéro de prise, plausible, durée de parole écartée en s, nombre de phonèmes)."""
    voice, sid = spk["voice"], spk.get("speaker_id")
    nph = synth.n_phonemes(voice, text)
    short = nph <= 12
    gap_ok = 0.25 if short else 0.50
    n_long = len(re.findall(r"[,:;—–]|\.\.\.|…", text.rstrip(".!?…")))        # pauses de ponctuation à l'intérieur de la phrase
    lo, hi = plausible_speech(nph, k)
    target = (lo * hi) ** 0.5
    best, tried = None, set()
    for take, (lsm, ns, punct) in enumerate(VARIANTS):
        t = text if punct is None else text.rstrip(".!?…") + punct
        if (t, lsm, ns) in tried:
            continue
        tried.add((t, lsm, ns))
        raw, sr = synth.say(voice, t, base_ls * lsm, seed, ns, sid)
        x16 = dsp.resample(raw, sr * f, SR_WORK)
        a, b = speech_bounds(dsp.hp(x16, 110, SR_WORK, 2), SR_WORK, gap_ok, n_long)
        dur = (b - a) / SR_WORK - MARGINS_S
        runs, fr = active_runs(dsp.hp(x16, 110, SR_WORK, 2), SR_WORK)
        spare = sum(r1 - r0 for r0, r1 in runs if r0 * fr >= b) * fr / SR_WORK
        if lo <= dur <= hi:
            return x16, a, b, take, True, spare, nph
        off = abs(np.log(max(dur, 1e-3) / target))
        if best is None or off < best[0]:
            best = (off, x16, a, b, take, dur, spare)
    off, x16, a, b, take, dur, spare = best
    if dur > hi:                                   # aucune prise plausible : on coupe à la durée maximale
        b = min(a + int((hi + MARGINS_S) * SR_WORK), b)
    return x16, a, b, take, False, spare, nph


def tighten(x, sr, max_pause=0.24, floor_db=-34.0):
    """Raccourcit à max_pause les silences internes plus longs (pause de virgule du modèle ≈ 0,45 s) : débit radio vif."""
    runs, fr = active_runs(x, sr, floor_db)
    pieces, start = [], 0
    for (a0, b0), (a1, b1) in zip(runs[:-1], runs[1:]):
        if (a1 - b0) * fr > max_pause * sr:
            keep = int(max_pause * sr)
            pieces.append(x[start:b0 * fr + keep // 2])
            start = a1 * fr - (keep - keep // 2)
    if not pieces:
        return x
    pieces.append(x[start:])
    n = int(0.004 * sr)
    return np.concatenate([dsp.fade_edges(p, n if i > 0 else 0, n if i < len(pieces) - 1 else 0) for i, p in enumerate(pieces)])


def fade_and_level(x, sr):
    y = dsp.fade_edges(x, int(0.006 * sr), int(0.015 * sr))
    y = y / (dsp.active_rms(y, sr) + 1e-12) * dsp.from_db(TARGET_DB)
    return 0.92 * np.tanh(y / 0.92)


# ================================================================ indicateur d'intelligibilité (type STOI simplifié)

def intel_proxy(ref, test, sr=SR_OUT):
    """Corrélation moyenne des enveloppes en bandes de tiers d'octave (250-3150 Hz) entre la voix propre et la voix traitée,
    sur des segments de 300 ms. 1 = identique ; au-dessus de ~0,75 la parole reste très intelligible."""
    n = min(len(ref), len(test))
    ref, test = ref[:n], test[:n]
    cs = [250, 315, 400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500, 3150]
    step = int(sr / 100)
    corrs = []
    for c in cs:
        lo, hi = c / 2 ** (1 / 6), min(c * 2 ** (1 / 6), sr * 0.49)
        e = []
        for s in (ref, test):
            b = dsp.bp(s, lo, hi, sr, 2)
            e.append(dsp.lp(np.abs(b), 20.0, sr, 2)[::step])
        a, b = e
        L = 30
        for i in range(0, len(a) - L, 5):
            sa, sb = a[i:i + L], b[i:i + L]
            if sa.std() < 1e-6 or sb.std() < 1e-6:
                continue
            corrs.append(np.corrcoef(sa, sb)[0, 1])
    return float(np.mean(corrs)) if corrs else 0.0


# ================================================================ programme principal

def read_bank(out):
    """Banque existante de <out> : (échantillons en flottants, index complet) ou None."""
    if not (out / "voices.json").exists() or not (out / "voices.wav").exists():
        return None
    x, _ = dsp.read_wav(out / "voices.wav")
    return x, json.loads((out / "voices.json").read_text(encoding="utf-8"))


def build_language(code, a, root, script):
    lg = LANGS[code]
    tx = Texts(code, root)
    atoms = collect_atoms(script, tx)
    if a.only:
        atoms = {k: v for k, v in atoms.items() if a.only in k}
    spk = script["speakers"] if lg["speakers"] is None else lg["speakers"]
    synth = Synth(Path(a.models), lg["models"])
    out = Path(a.out) / (code + (".only" if a.only else ""))       # --only : jamais par-dessus la vraie banque
    print(f"[{code}] {len(atoms)} phrases à préparer", flush=True)

    clips, clean_ref, stats, notes = {}, {}, {}, []
    pad = int(0.12 * SR_WORK)
    kept = {}
    old = read_bank(out) if a.reuse else None
    if old is not None:
        x0, meta0 = old
        spoken0 = meta0.get("spoken", {})
        speakers0 = meta0.get("speakers", {})
        for k0, (p0, n0) in meta0["clips"].items():
            if k0 in atoms and k0 not in a.redo:
                who0, text0 = atoms[k0]
                if spoken0.get(k0, text0) == text0 and speakers0.get(who0, spk[who0]) == spk[who0]:
                    kept[k0] = x0[p0:p0 + n0]
        print(f"[{code}] {len(kept)} phrases reprises de la banque existante, {len(atoms) - len(kept)} à synthétiser", flush=True)
    rate_log = {}                                                # intervenant -> [(durée / phonème)] des phrases longues
    n_fail = n_retake = 0
    for i, key in enumerate(sorted(atoms)):
        if key in kept:
            clips[key] = kept[key]
            continue
        who, text = atoms[key]
        cfg = spk[who]
        f = 2.0 ** (cfg["pitch_st"] / 12.0)
        seed = zlib.crc32(key.encode("utf-8")) & 0x7FFFFFFF
        x16, a0, b0, take, ok, spare, nph = clean_take(synth, cfg, text, f / cfg["rate"], f, seed, lg["plausible"])
        if not ok:
            n_fail += 1
            notes.append(f"  ÉCHEC   {key!r} : aucune prise plausible, coupée à la durée maximale")
        elif take > 0:
            n_retake += 1
            notes.append(f"  prise {take}  {key!r}")
        if spare > 0.25:
            notes.append(f"  écarté {spare:4.1f} s de parasite après {key!r}")
        if nph > 12:
            rate_log.setdefault(who, []).append(((b0 - a0) / SR_WORK - MARGINS_S) / nph)
        xc = tighten(dsp.hp(x16, 110, SR_WORK, 2)[a0:b0], SR_WORK)       # voix propre : phrase seule, pauses resserrées
        rng = np.random.default_rng(seed)
        y = process(np.concatenate([np.zeros(pad), xc, np.zeros(pad)]), PROFILES[who], rng,
                    drops=len(xc) / SR_WORK >= 0.8)[pad:-pad]                # pas de micro-coupure sur un mot isolé
        y8 = dsp.lp(dsp.resample(y, SR_WORK, SR_OUT), 3600, SR_OUT, 4)
        y8 = fade_and_level(y8, SR_OUT)
        clips[key] = y8
        if a.check:
            r8 = dsp.lp(dsp.resample(xc, SR_WORK, SR_OUT), 3600, SR_OUT, 4)
            clean_ref[key] = r8
            stats[key] = (who, intel_proxy(r8, y8), len(y8) / SR_OUT)
        if (i + 1) % 50 == 0:
            print(f"  [{code}] {i + 1}/{len(atoms)}", flush=True)
    if notes:
        print("\n".join(notes))
    for who, v in sorted(rate_log.items()):
        print(f"[{code}] {who:7s} débit des phrases longues : médiane {np.median(v):.3f} s/phonème, p90 {np.percentile(v, 90):.3f} (n = {len(v)})")
    print(f"[{code}] {n_fail} échec(s), {n_retake} prise(s) de remplacement")

    # --- banque : toutes les phrases à la suite, avec une garde de silence
    guard = np.zeros(int(0.03 * SR_OUT))
    pos = 0
    chunks, index = [], {}
    for key in sorted(clips):
        index[key] = [pos, len(clips[key])]
        chunks += [clips[key], guard]
        pos += len(clips[key]) + len(guard)
    bank = np.concatenate(chunks)
    out.mkdir(parents=True, exist_ok=True)
    dsp.write_wav8(out / "voices.wav", bank, SR_OUT)
    meta = {"rate": SR_OUT, "bits": 8, "gap_s": script.get("gap_s", 0.13), "clips": index,
            "speakers": {who: spk[who] for who in sorted({k.split("|")[0] for k in clips})},
            "spoken": {k: atoms[k][1] for k in sorted(clips) if k in atoms}}
    (out / "voices.json").write_text(json.dumps(meta, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"[{code}] banque : {len(index)} phrases, {len(bank) / SR_OUT:.0f} s, {(out / 'voices.wav').stat().st_size / 1e6:.2f} Mo -> {out}")
    if a.check:
        check(Path(a.check) / code, clips, clean_ref, stats)


def main():
    root = Path(__file__).resolve().parents[2]
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--script", default=str(root / "data" / "radio_script.json"))
    ap.add_argument("--out", default=str(root / "audio" / "radio"))
    ap.add_argument("--lang", default=",".join(LANGS), help="langues à produire, séparées par des virgules (défaut : toutes)")
    ap.add_argument("--models", default=os.environ.get("PIPER_MODELS", str(root / "tools" / "audio" / "models")))
    ap.add_argument("--only", default="", help="ne traiter que les atomes contenant ce texte (mise au point ; écrit dans <langue>.only)")
    ap.add_argument("--reuse", action="store_true", help="réutiliser les phrases déjà présentes dans la banque de sortie")
    ap.add_argument("--redo", action="append", default=[], metavar="CLÉ",
                    help="avec --reuse : refaire cette phrase (clé exacte, par exemple « base|Beau tir. ») ; option répétable")
    ap.add_argument("--check", default="", help="dossier de contrôle (spectrogrammes, indicateurs)")
    a = ap.parse_args()
    script = json.loads(Path(a.script).read_text(encoding="utf-8"))
    for code in [c.strip() for c in a.lang.split(",") if c.strip()]:
        if code not in LANGS:
            sys.exit(f"langue inconnue : {code} (connues : {', '.join(LANGS)})")
        build_language(code, a, root, script)


def check(chk, clips, clean_ref, stats):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    chk.mkdir(parents=True, exist_ok=True)
    print("--- intelligibilité (corrélation d'enveloppes, 1 = voix propre) ---")
    for who in ("base", "avion", "tireur"):
        v = [s[1] for k, s in stats.items() if s[0] == who]
        d = [s[2] for k, s in stats.items() if s[0] == who]
        if v:
            print(f"{who:7s} n={len(v):3d}  moyenne {np.mean(v):.3f}  min {np.min(v):.3f}  durée moyenne {np.mean(d):.2f} s")
    worst = sorted(stats.items(), key=lambda kv: kv[1][1])[:6]
    print("plus bas :", [(k, round(s[1], 2)) for k, s in worst])
    levels = [dsp.db(dsp.active_rms(c, SR_OUT)) for c in clips.values()]
    peaks = [dsp.db(np.max(np.abs(c))) for c in clips.values()]
    print(f"niveaux RMS actifs : {min(levels):.1f} .. {max(levels):.1f} dBFS ; crêtes max {max(peaks):.1f} dBFS")
    picks = [k for k in sorted(clips) if k.startswith("base|Nouveau groupe")][:1] \
        + [k for k in sorted(clips) if k.startswith("avion|Tireur, nouvel objectif")][:1] \
        + [k for k in sorted(clips) if k.startswith("tireur|Je les ai")][:1]
    picks = [k for k in picks if k in clean_ref]      # (phrases reprises de la banque : pas de voix propre à comparer)
    if not picks:
        return
    fig, ax = plt.subplots(len(picks), 2, figsize=(11, 3.1 * len(picks)), squeeze=False)
    for i, k in enumerate(picks):
        for j, (title, sig) in enumerate((("voix propre", clean_ref[k]), ("voix radio", clips[k]))):
            ax[i, j].specgram(sig, NFFT=256, Fs=SR_OUT, noverlap=192, cmap="magma", vmin=-120)
            ax[i, j].set_title(f"{k[:44]} — {title}", fontsize=8)
            ax[i, j].set_ylim(0, 4000)
    fig.tight_layout()
    fig.savefig(chk / "voix_spectrogrammes.png", dpi=80)
    plt.close(fig)


if __name__ == "__main__":
    main()
