"""Lieux stratégiques des secteurs (hôpitaux, cliniques, commissariats, mairies) : fabrique data/sensitive.json.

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
  * SITES ci-dessous : lieux écrits à la main, avec leur adresse. Position : géocodage de l'adresse par la Base Adresse Nationale
    (api-adresse.data.gouv.fr) ou, à défaut, reconnaissance de l'emprise sur la carte ; elle n'a pas à être exacte au mètre près,
    seulement à l'immeuble près (c'est le rapport de ce script qui le montre : distance de la position à l'immeuble retenu).
  * tools/city/sites_osm.json : extrait d'OpenStreetMap (licence ODbL, attribution à conserver : voir THIRD_PARTY_NOTICES.md), fabriqué
    par --fetch (requête Overpass sur les zones de jeu : amenity = hospital, clinic, police, townhall). Lu par défaut s'il existe.
    --osm export.json en lit un autre (export Overpass « out center tags », par exemple depuis https://overpass-turbo.eu).
    Les lieux de SITES passent d'abord : deux lieux sur le même immeuble n'en font qu'un (le premier gagne).
  Un lieu qu'on ne sait pas situer à l'immeuble près n'est PAS inscrit : mieux vaut pas de lieu qu'un faux lieu.

Usage (depuis la racine du dépôt) :
    python3 tools/city/sensitive.py                       # écrit data/sensitive.json
    python3 tools/city/sensitive.py --check               # rapport seulement
    python3 tools/city/sensitive.py --fetch               # (réseau) rafraîchit tools/city/sites_osm.json depuis Overpass, puis écrit
    python3 tools/city/sensitive.py --osm overpass.json   # avec un export Overpass déjà téléchargé (remplace sites_osm.json)
    python3 tools/city/sensitive.py --no-osm              # uniquement les lieux de SITES
Dépendances : numpy (comme le reste du convertisseur) ; --fetch n'utilise que la bibliothèque standard.
"""
import argparse
import datetime
import json
import math
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from geo import SECTORS, Frame          # noqa: E402
from rezone import ZONE_R, ZONE_CENTER  # noqa: E402

DATA = os.path.join(HERE, "..", "..", "data")
OSM_FILE = os.path.join(HERE, "sites_osm.json")      # extrait d'OpenStreetMap mémorisé par --fetch (lu par défaut)
OVERPASS = "https://overpass-api.de/api/interpreter"
WEIGHT = 2                  # poids des civils d'un lieu stratégique (pertes et sauvetages comptent double)
MIN_AREA = 150.0            # m² : on n'accroche pas un lieu à un appentis
FETCH_TRIES = 12            # essais d'Overpass avant d'abandonner (le réseau coupe parfois la connexion au milieu de l'échange)
FETCH_MARGIN = 150.0        # m : l'extraction déborde de la zone de jeu (le rapport signale les lieux « hors zone »)
NAME_MAX = 30               # caractères : les noms s'affichent dans le bandeau du foyer et les étiquettes du jeu

# genre -> libellés, effectif minimal des habitants (le jeu relève l'immeuble à ce nombre : un hôpital sans personne ne serait pas
# stratégique), rayon d'accroche (m) quand le point n'est dans aucun immeuble (le centre d'un hôpital tombe souvent dans une cour)
KINDS = {
    "hospital": {"name": "Hôpital", "short": "HÔPITAL", "occ_min": 36},
    "clinic": {"name": "Clinique", "short": "CLINIQUE", "occ_min": 24},
    "police": {"name": "Commissariat", "short": "POLICE", "occ_min": 24},
    "townhall": {"name": "Mairie", "short": "MAIRIE", "occ_min": 20},
}
SNAP = {"hospital": 80.0, "clinic": 60.0, "police": 40.0, "townhall": 40.0}
WARN_SNAP = {"hospital": 60.0, "clinic": 40.0, "police": 25.0, "townhall": 25.0}     # au-delà, le rapport demande de vérifier l'immeuble

# OpenStreetMap range sous amenity=clinic aussi les cabinets et centres de santé : seuls les noms de cliniques et d'hôpitaux comptent
CLINIC_NAME = re.compile(r"clinique|polyclinique|h[oô]pital|centre hospitalier|institut", re.IGNORECASE)
OSM_TAGS = ("name", "official_name", "amenity", "healthcare", "operator", "addr:housenumber", "addr:street", "addr:postcode",
            "addr:city", "ref:FR:FINESS")

# Lieux écrits à la main (secteur -> liste). lon/lat : position de l'adresse ou centre de l'immeuble ; addr : adresse postale ;
# src : d'où vient la position. Les noms restent courts (NAME_MAX).
SITES = {
    "quartier_latin": [
        # le plus grand bâtiment du complexe à cours, à l'est de la rue de la Cité, entre le parvis de Notre-Dame et la Seine (6 464 m²)
        {"id": "hotel_dieu", "kind": "hospital", "name": "Hôtel-Dieu", "lon": 2.34888, "lat": 48.85479,
         "addr": "1 parvis Notre-Dame, 75004 Paris", "src": "emprise reconnue sur la carte"},
        # le grand bloc carré de l'île de la Cité, au sud du Tribunal de commerce, à l'est du boulevard du Palais (12 281 m²)
        {"id": "prefecture_police", "kind": "police", "name": "Préfecture de Police", "lon": 2.34673, "lat": 48.85437,
         "addr": "7 boulevard du Palais, 75004 Paris", "src": "emprise reconnue sur la carte"},
        # Mairie du 5e (Hittorff) : symétrique de la faculté de droit de l'autre côté de la rue Soufflot (Ville de Paris), donc au sud-ouest du
        # Panthéon ; Wikimédia Commons la place à 48°50'45" N, 2°20'40" E. L'ensemble est une série d'immeubles de 17 m de haut qui longent la rue ;
        # on prend l'élément du nord, le seul dont le centre est dans la zone de jeu (la zone passe au milieu de la mairie).
        {"id": "mairie_5e", "kind": "townhall", "name": "Mairie du 5e", "lon": 2.344425, "lat": 48.846166,
         "addr": "21 place du Panthéon, 75005 Paris", "src": "Wikimédia Commons + symétrie avec la faculté de droit ; emprise reconnue sur la carte"},
        # le centre de la way OpenStreetMap 184552908 (« Commissariat de police de Paris 5e et 6e arrondissements »), dans l'immeuble de 41 x 20 m
        {"id": "commissariat_5e_6e", "kind": "police", "name": "Commissariat 5e et 6e", "lon": 2.34828, "lat": 48.84941,
         "addr": "4 rue de la Montagne Sainte-Geneviève, 75005 Paris", "src": "OpenStreetMap way 184552908"},
    ],
    # Montmartre : la zone est centrée en (40, -200) (voir rezone.py) pour contenir ces deux lieux, qui étaient à 600 et 700 m du centre de la carte.
    "montmartre": [
        # le point d'OpenStreetMap et le géocodeur national (79 rue de Clignancourt) tombent sur le même immeuble de 18 x 13 m
        {"id": "commissariat_18e", "kind": "police", "name": "Commissariat du 18e", "lon": 2.348045, "lat": 48.889637,
         "addr": "79 rue de Clignancourt, 75018 Paris", "src": "OpenStreetMap node 1199394987 ; Base Adresse Nationale"},
        {"id": "mairie_18e", "kind": "townhall", "name": "Mairie du 18e", "lon": 2.344429, "lat": 48.892079,
         "addr": "1 place Jules Joffrin, 75018 Paris", "src": "OpenStreetMap way 28882087 ; Base Adresse Nationale"},
    ],
    # Les Halles : la zone reste centrée sur la carte. La mairie du 2e n'est plus une mairie depuis le regroupement en Paris Centre (2020) : le bâtiment
    # sert de « Fabrique de la solidarité » (Ville de Paris), OpenStreetMap le tient encore pour une mairie.
    "halles": [
        # polygone d'OpenStreetMap « Sûreté territoriale de Paris », adresse 61 rue Jean-Jacques Rousseau (le géocodeur national la place dans le même immeuble, de 124 x 76 m : sans doute la Poste du Louvre)
        {"id": "surete_territoriale", "kind": "police", "name": "Sûreté territoriale", "lon": 2.344206, "lat": 48.86454,
         "addr": "61 rue Jean-Jacques Rousseau, 75001 Paris", "src": "OpenStreetMap way 1050626959 ; Base Adresse Nationale"},
        {"id": "ex_mairie_2e", "kind": "townhall", "name": "Ex-mairie du 2e", "lon": 2.340591, "lat": 48.866735,
         "addr": "8 rue de la Banque, 75002 Paris", "src": "OpenStreetMap relation 546790 ; Base Adresse Nationale ; Ville de Paris"},
        {"id": "clinique_champs_elysees", "kind": "clinic", "name": "Clinique des Champs-Élysées", "lon": 2.352492, "lat": 48.865651,
         "addr": "86 boulevard de Sébastopol, Paris", "src": "OpenStreetMap node 12043096544"},
    ],
    # La Défense : la zone est centrée en (0, -170) pour contenir le commissariat (déjà à 340 m du centre de la carte) et la mairie de quartier de l'Arche (à 680 m).
    "defense": [
        # le point d'OpenStreetMap (étiquette officielle « Commissariat de police de La Défense ») et un annuaire donnent le même immeuble, au bord de l'avenue André-Prothin
        {"id": "commissariat_defense", "kind": "police", "name": "Commissariat de La Défense", "lon": 2.242212, "lat": 48.891299,
         "addr": "9 avenue André Prothin, 92400 Courbevoie", "src": "OpenStreetMap node 202289605 ; préfecture de police"},
        {"id": "mairie_arche", "kind": "townhall", "name": "Mairie de quartier de l'Arche", "lon": 2.238513, "lat": 48.898134,
         "addr": "40 avenue de l'Arche, 92400 Courbevoie", "src": "OpenStreetMap node 3929773235"},
    ],
    # Stade de France : la zone est centrée en (200, 280) (voir rezone.py) pour contenir la clinique du Grand Stade, à 650 m de l'ancien centre.
    "stade": [
        {"id": "clinique_grand_stade", "kind": "clinic", "name": "Clinique du Grand Stade", "lon": 2.366577, "lat": 48.92585,
         "addr": "130 rue Danielle Casanova, 93200 Saint-Denis", "src": "OpenStreetMap way 63992078 ; Base Adresse Nationale"},
    ],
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


# objets d'OpenStreetMap écartés à la main : « type/id » -> raison (rappelée dans le rapport)
EXCLUDE = {
    "way/1517055301": "cabinet médical étiqueté « hôpital » dans OpenStreetMap",
    "node/2368932142": "brigade de police (une unité), pas un commissariat",
    "node/8661670033": "brigade de police (une unité), pas un commissariat",
    "way/53657334": "compagnies motocyclistes de la préfecture de police (une unité), pas un commissariat",
    "node/12304926486": "poste de police sans nom, au bord de la zone : immeuble non vérifié",
}

# abréviations des noms d'OpenStreetMap pour l'affichage (expression, remplacement)
SHORTEN = (
    (r"\bCommissariat (?:central )?de police\b", "Commissariat"),
    (r"\bPolice nationale\b", "Police"),
    (r"\s+arrondissements?\b", ""),
    (r"\bde Paris (?=\d)", ""),
    (r"\bCentre hospitalier\b", "CH"),
)


def clean_name(name):
    """Nom court pour l'affichage : abréviations de SHORTEN, « de Paris » en fin de nom retiré, espaces réduits, coupé à NAME_MAX caractères (sur un mot)."""
    t = " ".join(str(name).split())
    for pat, rep in SHORTEN:
        t = re.sub(pat, rep, t, flags=re.IGNORECASE)
    t = " ".join(t.split())
    t = re.sub(r"\s+de Paris$", "", t)
    if len(t) > NAME_MAX:
        cut = t[:NAME_MAX - 1]
        if " " in cut:
            cut = cut[:cut.rfind(" ")]
        t = cut.rstrip(" -,;:") + "…"
    return t


def osm_kind(tags):
    """Genre de lieu d'un objet OpenStreetMap ('' s'il ne nous intéresse pas)."""
    amenity = tags.get("amenity", "")
    if amenity in ("hospital", "police", "townhall"):
        return amenity
    if amenity == "clinic" and CLINIC_NAME.search(tags.get("name", "") + " " + tags.get("official_name", "")):
        return "clinic"
    if tags.get("healthcare") == "hospital":
        return "hospital"
    return ""


def from_osm(path):
    """Lieux d'un export Overpass (« out center tags ») ou de sites_osm.json : [{"kind", "name", "lon", "lat", "addr", "src"}]."""
    doc = json.load(open(path, encoding="utf-8"))
    out = []
    for el in doc.get("elements", []):
        tags = el.get("tags", {})
        kind = osm_kind(tags)
        if not kind:
            continue
        pos = el if "lat" in el else el.get("center", {})
        if "lat" not in pos or "lon" not in pos:
            continue
        name = tags.get("name") or tags.get("official_name") or KINDS[kind]["name"]
        addr = " ".join(x for x in (tags.get("addr:housenumber", ""), tags.get("addr:street", "")) if x)
        if addr and tags.get("addr:postcode"):
            addr += ", " + tags["addr:postcode"] + (" " + tags["addr:city"] if tags.get("addr:city") else "")
        key = "%s/%s" % (el.get("type", "?"), el.get("id", "?"))
        out.append({"kind": kind, "name": clean_name(name), "lon": float(pos["lon"]), "lat": float(pos["lat"]), "addr": addr,
                    "src": "OpenStreetMap " + key, "key": key})
    out.sort(key=lambda e: (e["kind"], e["name"], e["lon"], e["lat"]))     # l'ordre du fichier ne change pas le résultat
    return out


def zone_bbox(sid, extra=FETCH_MARGIN):
    """Boîte (sud, ouest, nord, est) en degrés autour de la zone de jeu du secteur, élargie de `extra` mètres."""
    lon0, lat0 = SECTORS[sid]["lonlat"]
    zx, zz = ZONE_CENTER.get(sid, (0.0, 0.0))
    m_lat = 111195.0
    m_lon = 111195.0 * math.cos(math.radians(lat0))
    lat_c = lat0 - zz / m_lat               # z va vers le sud
    lon_c = lon0 + zx / m_lon
    r = ZONE_R + extra
    return lat_c - r / m_lat, lon_c - r / m_lon, lat_c + r / m_lat, lon_c + r / m_lon


def overpass_query():
    parts = []
    for sid in SECTORS:
        box = "%.5f,%.5f,%.5f,%.5f" % zone_bbox(sid)
        parts.append('nwr["amenity"~"^(hospital|clinic|police|townhall)$"](%s);' % box)
        parts.append('nwr["healthcare"="hospital"](%s);' % box)
    return "[out:json][timeout:120];\n(\n  " + "\n  ".join(parts) + "\n);\nout center tags;\n"


def fetch_osm(path):
    """(Réseau) Interroge Overpass sur les zones de jeu et écrit l'extrait réduit (position + quelques étiquettes) dans `path`."""
    import urllib.error
    import urllib.parse
    import urllib.request
    data = urllib.parse.urlencode({"data": overpass_query()}).encode("utf-8")
    req = urllib.request.Request(OVERPASS, data=data, headers={"User-Agent": "city-tools/1.0 (python-urllib)"})
    last = None
    for k in range(1, FETCH_TRIES + 1):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                doc = json.load(r)
            break
        except (urllib.error.URLError, OSError, ValueError) as e:      # connexion coupée, délai dépassé, réponse tronquée
            last = e
            print("Overpass : essai %d/%d échoué (%s)" % (k, FETCH_TRIES, e), flush=True)
            if k < FETCH_TRIES:
                time.sleep(min(5 * k, 30))
    else:
        raise SystemExit("Overpass injoignable : %s" % last)
    els = []
    for el in doc.get("elements", []):
        pos = el if "lat" in el else el.get("center", {})
        if "lat" not in pos or "lon" not in pos:
            continue
        tags = {k: v for k, v in el.get("tags", {}).items() if k in OSM_TAGS}
        els.append({"type": el.get("type", "?"), "id": el.get("id", 0), "lat": round(float(pos["lat"]), 6), "lon": round(float(pos["lon"]), 6),
                    "tags": tags})
    els.sort(key=lambda e: (e["type"], e["id"]))
    out = {
        "_commentaire": "Extrait d'OpenStreetMap (Overpass) des hôpitaux, cliniques, commissariats et mairies autour des zones de jeu : position et quelques "
                        "étiquettes seulement. Fabriqué par « python3 tools/city/sensitive.py --fetch ». © contributeurs OpenStreetMap, licence ODbL.",
        "format": "pnc-osm-sites-1",
        "fetched": datetime.date.today().isoformat(),
        "elements": els,
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("extrait OpenStreetMap : %d objets -> %s" % (len(els), os.path.normpath(path)))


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
    out, report, used, ids = [], [], set(), set()
    for c in cands:
        x, z = fr.local_lonlat(c["lon"], c["lat"])
        tag = "%s (%s)" % (c["name"], c["kind"])
        if c.get("key") in EXCLUDE:
            report.append("   écarté à la main  %s : %s" % (tag, EXCLUDE[c["key"]]))
            continue
        b = snap(bs, x, z, SNAP[c["kind"]])
        if b is None:
            report.append("   écarté  %s : aucun immeuble à moins de %.0f m de (%.0f, %.0f)" % (tag, SNAP[c["kind"]], x, z))
            continue
        cx, cz, w, d, yaw, h, occ = bs[b]
        dz = math.hypot(cx - zc[0], cz - zc[1])
        near = corners_dist(bs[b], x, z)
        if b in used:
            report.append("   doublon %s : immeuble %d déjà pris" % (tag, b))
            continue
        if dz > ZONE_R:
            report.append("   hors zone %s : immeuble %d à %.0f m du centre de la zone (rayon %.0f m)" % (tag, b, dz, ZONE_R))
            continue
        used.add(b)
        sid_ = c.get("id") or slug(c["name"])
        k = 2
        while sid_ in ids:
            sid_ = "%s_%d" % (c.get("id") or slug(c["name"]), k)
            k += 1
        ids.add(sid_)
        site = {"id": sid_, "kind": c["kind"], "name": c["name"], "x": round(cx, 1), "z": round(cz, 1),
                "w": round(w, 1), "d": round(d, 1), "h": round(h, 1), "occ": int(occ)}
        if c.get("addr"):
            site["addr"] = c["addr"]
        if c.get("src"):
            site["src"] = c["src"]
        out.append(site)
        warn = "   <- À VÉRIFIER : position à %.0f m de l'immeuble" % near if near > WARN_SNAP[c["kind"]] else ""
        report.append("   gardé   %s : immeuble %d, %.0fx%.0f m, h %.0f m, %d hab., à %.0f m du centre de la zone, position à %.0f m de l'immeuble%s"
                      % (tag, b, w, d, h, occ, dz, near, warn))
    return out, report


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--osm", help="export Overpass (JSON, out center) à ajouter aux lieux écrits à la main (remplace sites_osm.json)")
    ap.add_argument("--no-osm", action="store_true", help="ne lit aucun extrait OpenStreetMap : seulement les lieux de SITES")
    ap.add_argument("--fetch", action="store_true", help="(réseau) rafraîchit tools/city/sites_osm.json depuis Overpass avant de construire")
    ap.add_argument("--out", default=os.path.join(DATA, "sensitive.json"))
    ap.add_argument("--check", action="store_true", help="rapport seulement, rien n'est écrit")
    a = ap.parse_args()
    if a.fetch:
        fetch_osm(OSM_FILE)
    osm_path = a.osm or (OSM_FILE if os.path.exists(OSM_FILE) else "")
    extra = from_osm(osm_path) if (osm_path and not a.no_osm) else []
    if extra:
        print("extrait OpenStreetMap lu : %s (%d lieux)" % (os.path.normpath(osm_path), len(extra)))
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
        "_commentaire": "Lieux stratégiques (hôpitaux, cliniques, commissariats, mairies) : leurs civils comptent double (pertes et sauvetages), et l'un "
                        "d'eux peut être le foyer d'infection de la mission (clé « boss » de data/mission_0X.json). Fichier fabriqué par "
                        "tools/city/sensitive.py : x et z sont le centre de l'immeuble retenu (repère local du secteur, mètres), w, d, h, occ, addr et src "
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
