"""Lieux stratégiques des secteurs (hôpitaux, commissariats, mairies) : fabrique data/sensitive.json.

Dans le jeu, un lieu stratégique est un immeuble de la carte dont les civils comptent double (pertes et sauvetages) ; l'un d'eux
peut devenir le foyer d'infection de la mission (clé « boss » de data/mission_0X.json). Ce script relie des positions réelles
(longitude, latitude) aux immeubles des cartes déjà converties (data/cities/*.json), sans refaire la conversion :

  1. position (lon, lat) -> repère local du secteur (même projection que make_city.py : geo.Frame) ;
  2. immeuble qui contient le point ; à défaut le plus proche dans le rayon d'accroche du genre de lieu (SNAP[kind]), de 150 m² au moins ;
  3. le lieu est gardé s'il est DANS LA ZONE DE JEU (disque de 600 m, voir rezone.py) : hors de la zone, ni infectés ni civils
     n'apparaissent, et la visée n'y accède pas ;
  4. le fichier écrit porte le CENTRE de l'immeuble retenu (le jeu retrouve l'immeuble par ce point : BuildingSystem.building_at),
     avec sa taille à titre de contrôle.

Sources des positions
  * SITES ci-dessous : lieux écrits à la main. Ils ont été reconnus sur la carte (emprise caractéristique à côté d'un repère connu) et
    recalés sur leur immeuble, car aucune base de lieux n'était joignable depuis l'environnement où le jeu a été écrit. Un lieu
    qu'on ne sait pas situer à l'immeuble près n'est PAS inscrit : mieux vaut pas de lieu qu'un faux lieu.
  * --osm export.json : un export d'OpenStreetMap au format Overpass (licence ODbL, attribution à conserver : voir THIRD_PARTY_NOTICES.md).
    Requête à lancer sur https://overpass-turbo.eu (« Exporter » > données brutes JSON) :

        [out:json][timeout:90];
        nwr["amenity"~"^(hospital|police|townhall)$"](48.80,2.20,48.95,2.42);
        out center tags;

    Les lieux de l'export s'ajoutent à SITES ; deux lieux sur le même immeuble n'en font qu'un (le premier gagne).

Usage (depuis la racine du dépôt) :
    python3 tools/city/sensitive.py                       # écrit data/sensitive.json
    python3 tools/city/sensitive.py --check               # rapport seulement
    python3 tools/city/sensitive.py --osm overpass.json   # avec un export Overpass
Dépendances : numpy (comme le reste du convertisseur).
"""
import argparse
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from geo import SECTORS, Frame          # noqa: E402
from rezone import ZONE_R, ZONE_CENTER  # noqa: E402

DATA = os.path.join(HERE, "..", "..", "data")
WEIGHT = 2                  # poids des civils d'un lieu stratégique (pertes et sauvetages comptent double)
MIN_AREA = 150.0            # m² : on n'accroche pas un lieu à un appentis

# genre -> libellés, effectif minimal des habitants (le jeu relève l'immeuble à ce nombre : un hôpital sans personne ne serait pas
# stratégique), rayon d'accroche (m) quand le point n'est dans aucun immeuble (le centre d'un hôpital tombe souvent dans une cour)
KINDS = {
    "hospital": {"name": "Hôpital", "short": "HÔPITAL", "occ_min": 36},
    "police": {"name": "Commissariat", "short": "POLICE", "occ_min": 24},
    "townhall": {"name": "Mairie", "short": "MAIRIE", "occ_min": 20},
}
SNAP = {"hospital": 80.0, "police": 40.0, "townhall": 40.0}

# Lieux écrits à la main (secteur -> liste). lon/lat : centre de l'immeuble principal, relevé sur la carte.
SITES = {
    "quartier_latin": [
        # le plus grand bâtiment du complexe à cours, à l'est de la rue de la Cité, entre le parvis de Notre-Dame et la Seine (6 464 m²)
        {"id": "hotel_dieu", "kind": "hospital", "name": "Hôtel-Dieu", "lon": 2.34888, "lat": 48.85479},
        # le grand bloc carré de l'île de la Cité, au sud du Tribunal de commerce, à l'est du boulevard du Palais (12 281 m²)
        {"id": "prefecture_police", "kind": "police", "name": "Préfecture de Police", "lon": 2.34673, "lat": 48.85437},
    ],
    # Montmartre, Les Halles, La Défense et le Stade de France : aucun hôpital, commissariat ni mairie n'a pu être situé avec certitude
    # dans le disque de jeu (les plus proches sont à plus de 700 m : mairie du 18e, hôpital Lariboisière, mairie du 1er…). À compléter
    # avec --osm.
}


def corners_dist(b, x, z):
    """Distance (m) d'un point à l'emprise rectangulaire orientée b = [cx, cz, w, d, yaw, h, occ] (0 si dedans)."""
    cx, cz, w, d, yaw = b[:5]
    dx, dz = x - cx, z - cz
    c, s = math.cos(yaw), math.sin(yaw)
    lx = dx * c - dz * s
    lz = dx * s + dz * c
    return math.hypot(max(abs(lx) - w / 2.0, 0.0), max(abs(lz) - d / 2.0, 0.0))


def snap(buildings, x, z, r):
    """Indice de l'immeuble qui contient (x, z), sinon du plus proche dans r (à égalité, le plus grand) ; None s'il n'y en a pas."""
    best = None
    best_key = None
    for i, b in enumerate(buildings):
        if b[2] * b[3] < MIN_AREA:
            continue
        d = corners_dist(b, x, z)
        if d > r:
            continue
        key = (round(d, 1), -b[2] * b[3])
        if best_key is None or key < best_key:
            best, best_key = i, key
    return best


def from_osm(path):
    """Lieux d'un export Overpass : [{"kind", "name", "lon", "lat", "src"}]."""
    doc = json.load(open(path, encoding="utf-8"))
    out = []
    for el in doc.get("elements", []):
        tags = el.get("tags", {})
        kind = tags.get("amenity", "")
        if kind not in KINDS:
            continue
        pos = el if "lat" in el else el.get("center", {})
        if "lat" not in pos or "lon" not in pos:
            continue
        out.append({"kind": kind, "name": tags.get("name", KINDS[kind]["name"]), "lon": float(pos["lon"]), "lat": float(pos["lat"]),
                    "src": "osm %s/%s" % (el.get("type", "?"), el.get("id", "?"))})
    return out


def slug(s):
    t = s.lower()
    for a, b in (("é", "e"), ("è", "e"), ("ê", "e"), ("à", "a"), ("â", "a"), ("ô", "o"), ("î", "i"), ("ï", "i"), ("ç", "c"), ("'", "_"), ("’", "_")):
        t = t.replace(a, b)
    return "".join(c if c.isalnum() else "_" for c in t).strip("_")


def build_sector(sid, extra):
    """Lieux d'un secteur : liste de dictionnaires prêts pour data/sensitive.json, et rapport (lignes de texte)."""
    path = os.path.join(DATA, "cities", sid + ".json")
    doc = json.load(open(path, encoding="utf-8"))
    bs = doc["buildings"]
    fr = Frame(SECTORS[sid]["lonlat"])
    zc = ZONE_CENTER.get(sid, (0.0, 0.0))
    cands = list(SITES.get(sid, []))
    for e in extra:
        x, z = fr.local_lonlat(e["lon"], e["lat"])
        if fr.inside((x, z)):
            cands.append(e)
    out, report, used = [], [], set()
    for c in cands:
        x, z = fr.local_lonlat(c["lon"], c["lat"])
        b = snap(bs, x, z, SNAP[c["kind"]])
        tag = "%s (%s)" % (c["name"], c["kind"])
        if b is None:
            report.append("   écarté  %s : aucun immeuble à moins de %.0f m de (%.0f, %.0f)" % (tag, SNAP[c["kind"]], x, z))
            continue
        cx, cz, w, d, yaw, h, occ = bs[b]
        dz = math.hypot(cx - zc[0], cz - zc[1])
        if b in used:
            report.append("   doublon %s : immeuble %d déjà pris" % (tag, b))
            continue
        if dz > ZONE_R:
            report.append("   hors zone %s : immeuble %d à %.0f m du centre de la zone (rayon %.0f m)" % (tag, b, dz, ZONE_R))
            continue
        used.add(b)
        sid_ = c.get("id") or slug(c["name"])
        out.append({"id": sid_, "kind": c["kind"], "name": c["name"], "x": round(cx, 1), "z": round(cz, 1),
                    "w": round(w, 1), "d": round(d, 1), "h": round(h, 1), "occ": int(occ)})
        report.append("   gardé   %s : immeuble %d, %.0fx%.0f m, h %.0f m, %d hab., à %.0f m du centre de la zone" % (tag, b, w, d, h, occ, dz))
    return out, report


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--osm", help="export Overpass (JSON, out center) à ajouter aux lieux écrits à la main")
    ap.add_argument("--out", default=os.path.join(DATA, "sensitive.json"))
    ap.add_argument("--check", action="store_true", help="rapport seulement, rien n'est écrit")
    a = ap.parse_args()
    extra = from_osm(a.osm) if a.osm else []
    sectors = {}
    total = 0
    for sid in SECTORS:
        sites, report = build_sector(sid, extra)
        sectors[sid] = sites
        total += len(sites)
        print("%s : %d lieu%s dans la zone de jeu" % (sid, len(sites), "x" if len(sites) > 1 else ""))
        for line in report:
            print(line)
    doc = {
        "_commentaire": "Lieux stratégiques (hôpitaux, commissariats, mairies) : leurs civils comptent double (pertes et sauvetages), et l'un d'eux "
                        "peut être le foyer d'infection de la mission (clé « boss » de data/mission_0X.json). Fichier fabriqué par "
                        "tools/city/sensitive.py : x et z sont le centre de l'immeuble retenu (repère local du secteur, mètres), w, d, h et occ "
                        "ne servent qu'au contrôle. kinds : libellés et effectif minimal des habitants (relevé à ce nombre au chargement) ; "
                        "weight : poids des civils d'un lieu stratégique. Seuls les lieux situés dans la zone de jeu (600 m) sont inscrits.",
        "format": "pnc-sensitive-1",
        "weight": WEIGHT,
        "kinds": KINDS,
        "sectors": sectors,
    }
    print("total : %d lieu%s" % (total, "x" if total > 1 else ""))
    if a.check:
        return
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("écrit :", os.path.normpath(a.out))


if __name__ == "__main__":
    main()
