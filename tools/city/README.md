# Cartes réelles de Paris — convertisseur

Ce dossier fabrique les cinq secteurs du jeu (`data/cities/*.json`, format `pnc-city-2`) à partir de données
géographiques réelles de Paris et de la petite couronne. Le jeu lit seulement les JSON ; ces scripts ne servent
qu'à les régénérer.

## Sources (lecture seule, extraits tiers hébergés sur GitHub)

| Donnée | Fichier utilisé | Origine | Licence |
|---|---|---|---|
| Bâtiments (emprises, hauteurs), monuments, eau | `paris.bin` (format « PRS2 ») dans le dépôt `nave20/foundry-wod-control-room`, commit `add26b25a747970d10f18c77a440f45310ac6211` | IGN BD TOPO | Licence Ouverte 2.0 |
| Rues, ponts, parcs, eau (Paris + zone de La Défense) | `paris-osm.bin` (format « PAO3 ») dans `kik0s/paris-map-template`, commit `a1cf0d625f412fd70c341a2fe34ea1d4e91041b3` | OpenStreetMap | ODbL — © contributeurs OpenStreetMap |
| Stations de métro (lignes 1 à 6 et 14) | `metro/line_*.json` dans `atom-84/fluctuat-nec-mergitur-d3`, commit `1406a5d7063faf6fe3a4b6218309788d18cb090a` (données de 2016) | non précisée | aucune licence dans le dépôt : seules les **positions** des stations sont utilisées (faits géographiques) |

Les noms de repères (`landmarks.py`) sont écrits à la main ; un repère n'est conservé que si une donnée réelle (bâtiment,
parc ou plan d'eau) existe à proximité.

## Régénérer

```
pip install numpy scipy shapely pyproj mapbox-earcut numba scikit-image opencv-python-headless networkx skan matplotlib
python3 tools/city/make_city.py                      # les 5 secteurs -> data/cities/
python3 tools/city/make_city.py halles --preview /tmp/apercus   # un secteur + image d'aperçu
```

Les chemins des sources se règlent avec `--prs`, `--osm`, `--metro` (ou les variables `PNC_PRS`, `PNC_OSM`, `PNC_METRO`).
La génération est déterministe (graines dans `CFG`) : mêmes sources, mêmes fichiers.

## Ce que fait le convertisseur

1. **Bâtiments** : chaque emprise est décomposée en rectangles orientés (rectangle minimal si l'emprise est assez
   rectangulaire, sinon extraction gloutonne de rectangles maximaux sur une grille de 1 m). Les monuments (Notre-Dame,
   Louvre, Sacré-Cœur, Opéra…) sont fusionnés depuis la couche `monuments`, qui n'est pas dans `batiments`.
2. **Rues** : les tracés OSM sont noeudés (jonctions en T forcées, ponts rattachés), simplifiés, élagués ; la largeur
   de chaussée est estimée par la distance aux bâtiments. Hors de la zone couverte par l'extrait OSM (Saint-Denis,
   Aubervilliers, Puteaux…), les rues sont **déduites des vides entre bâtiments** (squelette des espaces libres) : elles
   sont donc approximatives, à la différence de celles de Paris intra-muros.
3. **Eau et parcs** : maillages triangulés (earcut) dessinés comme sols colorés ; îles de la Seine conservées.
4. **Occupants** : calculés d'après la surface et le nombre d'étages, avec des multiplicateurs par secteur (`CFG`) réglés pour
   l'équilibrage (La Défense est moins peuplée : 24 occupants au plus par tour). Ce sont des valeurs de **jeu**, pas des données de population.
5. **Stade de France** : l'anneau est reconstitué en tribunes (4 bâtiments de 100, 100, 70 et 70 occupants, `STAND_OCC` ;
   les assauts du secteur 5 les visent grâce à `min_occ` 60 dans `data/mission_05.json`).
6. **Points d'évacuation** (9 par secteur), **bouches de métro** (8 par secteur), **repères nommés**. Le jeu ne se joue que dans une **zone de 600 m de rayon** (clé `zone` des missions ; le centre de la carte, sauf à Montmartre, à La Défense et au Stade de France où `ZONE_CENTER` le décale de 130 à 205 m pour que le disque contienne des lieux stratégiques, voir plus bas) : `rezone.py` place donc les points d'évacuation (grille 3 × 3 resserrée) et les bouches de métro dans cette zone. Les bouches sont les vraies stations des lignes 1 à 6 et 14 qui s'y trouvent (une ou deux bouches par station, avec leur nom), complétées par des carrefours sans nom : La Défense n'a qu'une station dans ces lignes, Montmartre une (Anvers), le Stade de France aucune (sa station est sur le RER B). Les stations viennent de `tools/city/stations.json` (nom, longitude, latitude, lignes ; `--metro` accepte aussi un dossier de `line_*.json`). `python3 rezone.py <secteur>` corrige une carte déjà convertie sans refaire la conversion (déterministe : mêmes centres et mêmes stations, mêmes fichiers).

## Lieux stratégiques (`sensitive.py`)

`python3 tools/city/sensitive.py` fabrique `data/sensitive.json` : les hôpitaux, cliniques, commissariats et mairies dont les civils comptent double dans le jeu, et dont l'un peut être le
foyer d'infection d'une mission (voir le README du dépôt, « Lieux stratégiques… (lot 9) »). Il relie chaque position (longitude, latitude) à un immeuble des cartes **déjà converties**
(`data/cities/*.json`, sans refaire la conversion) et n'inscrit que les lieux situés dans la zone de jeu de 600 m. Sources : la liste écrite à la main dans le script (`SITES`, avec l'adresse et la
provenance de chaque position) et l'extrait d'OpenStreetMap `tools/city/sites_osm.json` (Overpass : `amenity` hospital, clinic, police ou townhall dans et autour des zones ; fabriqué par `--fetch`, qui
réessaie jusqu'à 12 fois). `--osm export.json` en lit un autre (export Overpass « out center tags »), `--no-osm` l'ignore. `EXCLUDE` écarte avec sa raison un objet d'OpenStreetMap qui n'en est pas un
(un cabinet médical étiqueté hôpital, des brigades de police). Licence ODbL, attribution à conserver. `--check` n'écrit rien et affiche le rapport (lieu gardé, hors zone, doublon, écarté ou « à vérifier »
quand la position est loin de l'immeuble retenu). Un lieu qu'on ne sait pas situer à l'immeuble près n'est pas inscrit.

État actuel : douze lieux, au moins un par secteur (Quartier latin 4, Montmartre 2, Les Halles 3, La Défense 2, Stade de France 1). Le centre de la zone de Montmartre, de La Défense et du Stade de France a été
déplacé pour les contenir (`ZONE_CENTER` de `rezone.py`). Pour déplacer un disque : modifier `ZONE_CENTER`, lancer `python3 rezone.py <secteur>`, mettre la clé `zone` de la mission à jour, puis relancer
`sensitive.py`. Mesurer d'abord ce que le déplacement coûte : population du disque, rayons des assauts et des objectifs de la mission (`radius` des vagues « assault » et des objectifs « hold » et « evac »
se mesurent depuis le centre de la zone), repères nommés qui doivent rester dedans.

## Limites connues

- Les hauteurs viennent de la BD TOPO (précision de l'ordre du mètre) ; les toits sont plats (boîtes).
- Les rectangles remplacent les formes réelles : la fidélité est celle d'une vue thermique à 2 500 – 3 000 m d'altitude.
- Les rues déduites (Stade de France, périphérie de La Défense) ne sont pas les vraies rues ; les grands ensembles et
  les voies ferrées peuvent y apparaître comme de simples chemins.
- Les stations de métro sont celles de 2016, lignes 1 à 6 et 14 uniquement.
