extends RefCounted
## Lieux stratégiques d'un secteur (hôpitaux, cliniques, commissariats, mairies) : data/sensitive.json, fabriqué par tools/city/sensitive.py.
## Les civils d'un lieu stratégique comptent double (pertes, score, sauvetages : BuildingSystem.weight) et l'un d'eux peut devenir le foyer
## d'infection de la mission (Director, clé « boss » du fichier de mission). Le fichier est facultatif : sans lui, ou pour un secteur qui
## n'a aucun lieu dans sa zone de jeu, la partie se passe de lieux stratégiques.

const Lang := preload("res://scripts/core/lang.gd")

const PATH := "res://data/sensitive.json"


## Contenu du fichier de données ({} s'il manque ou s'il est illisible).
static func load_cfg() -> Dictionary:
	var f := FileAccess.open(PATH, FileAccess.READ)
	if f == null:
		return {}
	var j = JSON.parse_string(f.get_as_text())
	return Lang.data("sensitive", j) if typeof(j) == TYPE_DICTIONARY else {}


## Lieux d'un secteur : [{id, kind, name, x, z, ...}] (x, z : centre de l'immeuble, repère local de la carte) ; vide si le secteur n'en a pas.
static func sites_of(cfg: Dictionary, sector: String) -> Array:
	var all: Dictionary = cfg.get("sectors", {})
	var lst = all.get(sector, [])
	return lst if typeof(lst) == TYPE_ARRAY else []
