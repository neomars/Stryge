# Licences des composants tiers

La licence MIT du fichier `LICENSE` couvre le **code** et le **contenu original** de Stryge. Elle ne remplace pas les
licences ci-dessous : elles restent applicables aux données et aux composants concernés, y compris dans les exécutables
(`.exe`, `.deb`, `.dmg`) qui les embarquent.

## Moteur Godot (embarqué dans chaque exécutable)

Godot Engine 4.7.2, https://godotengine.org.

> Copyright (c) 2014-present Godot Engine contributors.
> Copyright (c) 2007-2014 Juan Linietsky, Ariel Manzur.
>
> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated
> documentation files (the "Software"), to deal in the Software without restriction, including without limitation the
> rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit
> persons to whom the Software is furnished to do so, subject to the following conditions:
>
> The above copyright notice and this permission notice shall be included in all copies or substantial portions of the
> Software.
>
> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE
> WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR
> COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
> OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

Le moteur contient lui-même des composants tiers sous d'autres licences. Leur liste complète est dans les fichiers
`COPYRIGHT.txt` et `LICENSE.txt` du dépôt `godotengine/godot` (étiquette `4.7.2-stable`).

## Cartes de Paris (`data/cities/*.json`)

Ces fichiers sont des **données dérivées** : ils restent soumis aux licences de leurs sources, pas à la licence MIT.

| Donnée | Origine | Licence |
|---|---|---|
| Bâtiments (emprises, hauteurs), monuments, eau | IGN, BD TOPO | Licence Ouverte 2.0 |
| Rues, ponts, parcs, eau (Paris et La Défense) | OpenStreetMap | ODbL : © contributeurs OpenStreetMap |
| Positions des stations de métro (lignes 1 à 6 et 14, données de 2016) | extrait de dépôt GitHub tiers | **aucune licence indiquée** par ce dépôt : seules les positions sont utilisées |

Attribution à conserver si vous redistribuez le jeu : « Données : IGN BD TOPO (Licence Ouverte 2.0) ; © contributeurs
OpenStreetMap (ODbL) ». Les licences n'ont pas été vérifiées au-delà de ce que les dépôts sources indiquent : à contrôler
avant toute diffusion publique ou commerciale (en particulier l'effet de l'ODbL sur une base de données dérivée, et
l'absence de licence sur les positions du métro).

## Lieux stratégiques (`data/sensitive.json`, `tools/city/sites_osm.json`)

Les positions des douze lieux (hôpital, cliniques, commissariats, mairies) viennent d'OpenStreetMap (© contributeurs OpenStreetMap, ODbL) : `tools/city/sites_osm.json` est un extrait Overpass (position et
quelques étiquettes : nom, adresse) des objets `amenity` hospital, clinic, police et townhall autour des zones de jeu. Chaque lieu est recalé sur un immeuble des cartes ci-dessus (centre de l'immeuble). Les adresses
viennent de pages publiques (Ville de Paris, préfecture de police, annuaires) et ont été contrôlées avec le géocodeur de la Base Adresse Nationale, dont aucune donnée n'est embarquée (sa licence n'a pas été vérifiée).
Les cartes d'où viennent les immeubles gardent leurs licences. « © contributeurs OpenStreetMap » reste à conserver, comme pour les rues.

## Stations de métro (`tools/city/stations.json`)

Noms, longitudes, latitudes et lignes des stations utilisées pour les bouches de métro. Les positions sont celles des accès déjà placés dans les cartes, c'est-à-dire des nœuds de rue à 90 m au plus de la
station : elles viennent des positions des lignes 1 à 6 et 14 du dépôt `atom-84/fluctuat-nec-mergitur-d3` (voir plus haut : aucune licence dans ce dépôt, seules des positions, des faits géographiques, sont gardées).

## Voix de la radio (`audio/radio/<langue>/voices.wav`, cinq langues)

Voix de synthèse produites avec Piper, une banque par langue (français, anglais, espagnol, russe, allemand), puis déformées pour sonner
comme une radio d'avion (voir `tools/audio/make_voices.py`). Le moteur est le paquet `piper-tts` (https://github.com/OHF-voice/piper1-gpl,
licence **GPL-3.0 ou ultérieure**), utilisé seulement hors du jeu pour fabriquer les fichiers audio et jamais livré avec lui ; les modèles de
voix viennent de la version v0.0.2 de https://github.com/rhasspy/piper (dépôt sous licence MIT, licences des voix ci-dessous). La licence
d'un programme ne s'étend en principe pas aux fichiers qu'il produit, mais ce point n'a pas fait l'objet d'un avis juridique. Chaque banque dit
les mêmes répliques de `data/radio_script.json`, dans la langue : les nombres sont écrits en toutes lettres par
`tools/audio/numwords.py`, les textes lus propres à chaque langue sont dans `data/lang/<code>.json` (section `voice`).

Chaque modèle de voix a sa propre licence, liée à son jeu d'entraînement ; la colonne « licence » recopie la fiche du modèle
(`MODEL_CARD`, version v0.0.2 des voix de Piper). Aucun de ces modèles n'est livré avec le jeu : seules les phrases synthétisées le sont.

| Langue | Modèle Piper | Jeu de données | Licence (fiche du modèle) | Rôles |
|---|---|---|---|---|
| fr | `fr-siwis-medium` | SIWIS, université d'Édimbourg (https://datashare.is.ed.ac.uk/handle/10283/2353) | CC BY 4.0 | Lutèce |
| fr | `fr-gilles-low` | French Single Speaker Speech Dataset (https://www.kaggle.com/datasets/bryanpark/french-single-speaker-speech-dataset) | CC0 ; affiné à partir de la voix Ryan (voir ci-dessous) | Nocturne 2-1, Tireur |
| en | `en-us-libritts-high` | LibriTTS (https://www.openslr.org/60/) | CC BY 4.0 | les trois (locuteurs 64, 8 et 216) |
| es | `es-carlfm-x-low` | https://github.com/carlfm01/my-speech-datasets | domaine public | les trois |
| ru | `ru-irinia-medium` | RHVoice, voix Irina (https://github.com/RHVoice/RHVoice) | « GPLv2 » | les trois |
| de | `de-eva_k-x-low` | M-AILABS Speech Dataset (https://www.caito.de/2019/01/03/the-m-ailabs-speech-dataset/) | « voir l'adresse » | Lutèce |
| de | `de-thorsten-low` | Thorsten-Voice (https://github.com/thorstenMueller/Thorsten-Voice) | CC0 ; affiné à partir de la voix Ryan (voir ci-dessous) | Nocturne 2-1, Tireur |

Attributions demandées par les licences CC BY 4.0 : « The SIWIS French Speech Synthesis Database », université d'Édimbourg (Honnet,
Lazaridis, Garner, Yamagishi) ; « LibriTTS », Zen et al. (2019), d'après les enregistrements du projet LibriVox.

**Points à vérifier avant toute diffusion commerciale** (ce contrôle ne peut pas être fait par le dépôt lui-même) :

- **Voix russe.** La fiche de `ru-irinia-medium` annonce « GPLv2 » pour un enregistrement du projet RHVoice, dont les voix n'ont pas
  toutes la même licence : la licence réelle des enregistrements de la voix Irina n'a pas été confirmée. Sans confirmation que
  l'usage commercial est permis, refaire la banque russe avec une autre voix (`tools/audio/make_voices.py --lang ru`) avant
  de la diffuser.
- **Voix affinées à partir de Ryan.** `fr-gilles-low` et `de-thorsten-low` sont des modèles affinés à partir du modèle `en-us-ryan-low`,
  lui-même entraîné sur RyanSpeech (CC BY-NC-SA 4.0, usage non commercial). Les jeux d'affinage sont en CC0, mais les poids de départ
  viennent d'un modèle entraîné sur un jeu non commercial : la question de savoir si cela touche les phrases synthétisées n'est pas tranchée ici.
- **Voix allemande féminine.** La fiche de `de-eva_k-x-low` renvoie à la page du jeu M-AILABS pour la licence : à relire.

Les trois autres voix (SIWIS, LibriTTS, carlfm) sont entraînées « de zéro » sur des jeux de données en CC BY 4.0 ou dans le domaine public.

## Sons des armes (`audio/sfx/`)

Synthétisés par `tools/audio/make_sfx.py` : aucun échantillon tiers.
