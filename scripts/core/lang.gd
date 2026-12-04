extends RefCounted
## Langues du jeu : français, anglais, espagnol, russe, allemand.
##
## Tous les textes sont écrits en français dans les scripts et dans les fichiers de données ; ce texte français est la clé de la
## traduction : `Lang.t("Fermer")` rend « Close » en anglais (table data/lang/en.json). Le français ne passe par aucune table :
## `t()` rend son argument tel quel. Un texte sans traduction reste en français (le jeu ne plante jamais pour un texte manquant ;
## tools/i18n/check.py, lancé par la compilation, échoue en revanche tant qu'une clé manque).
##
## Les fichiers de données (missions, campagne, médailles...) sont traduits une fois à leur chargement : `Lang.data(nom, arbre)`
## traduit en place les valeurs texte des clés citées dans data/lang/schema.json.
##
## Langue choisie, par ordre de priorité : argument --lang=xx, réglage « lang » du profil du joueur, langue du système si le jeu la
## connaît (seulement avec le vrai profil), sinon l'anglais. Les essais et le pilote automatique restent en français sauf --lang.
## Le changement de langue en jeu enregistre le choix dans le profil et recharge la scène : tout est reconstruit dans la langue.

const CODES := ["fr", "en", "es", "ru", "de"]
## Nom de chaque langue dans sa propre langue (choix de la langue : un joueur doit reconnaître la sienne).
const NAMES := {"fr": "Français", "en": "English", "es": "Español", "ru": "Русский", "de": "Deutsch"}
const DIR := "res://data/lang/"
const DEFAULT_PROFILE := "user://profile.json"
const FALLBACK := "en"                  # langue du système inconnue du jeu

## Séparateur des milliers, par langue (« 12 345 », « 12,345 », « 12.345 »).
const THOUSANDS := {"fr": " ", "en": ",", "es": ".", "ru": " ", "de": "."}
## Mois : noms complets (au génitif en russe) et abréviations.
const MONTHS := {
	"fr": ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"],
	"en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
	"es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
	"ru": ["января", "февраля", "марта", "апреля", "мая", "июня", "июля", "августа", "сентября", "октября", "ноября", "декабря"],
	"de": ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"],
}
const MONTHS_SHORT := {
	"fr": ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."],
	"en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
	"es": ["ene.", "feb.", "mar.", "abr.", "may.", "jun.", "jul.", "ago.", "sept.", "oct.", "nov.", "dic."],
	"ru": ["янв.", "февр.", "марта", "апр.", "мая", "июня", "июля", "авг.", "сент.", "окт.", "нояб.", "дек."],
	"de": ["Jan.", "Feb.", "März", "Apr.", "Mai", "Juni", "Juli", "Aug.", "Sept.", "Okt.", "Nov.", "Dez."],
}

static var code := "fr"                 # langue en cours
static var _t: Dictionary = {}          # texte français -> traduction
static var _n: Dictionary = {}          # gabarit français au singulier -> formes (une de plus en russe)
static var _schema: Dictionary = {}     # data/lang/schema.json : clés texte de chaque fichier de données
static var _schema_loaded := false


# ---------------------------------------------------------------- choix de la langue

## Langue de la partie, choisie au démarrage avant le chargement des données. `profile_path` : profil lu (vide : pas de profil, donc
## ni réglage enregistré ni langue du système). Retourne le code retenu.
static func start(args: Dictionary, profile_path: String) -> String:
	var want := str(args.get("lang", "")).to_lower()
	if Engine.has_meta("pnc_lang"):
		want = str(Engine.get_meta("pnc_lang"))         # choix fait pendant cette exécution (la scène est rechargée à chaque changement)
	if not CODES.has(want) and profile_path != "":
		want = saved(profile_path)
		if not CODES.has(want) and profile_path == DEFAULT_PROFILE:
			want = system_language()
			if not CODES.has(want):
				want = FALLBACK
	use(want)                           # un code inconnu donne le français
	return code


## Réglage « lang » d'un fichier de profil (chaîne vide si le fichier ou le réglage manque).
static func saved(path: String) -> String:
	if path == "" or not FileAccess.file_exists(path):
		return ""
	var j = JSON.parse_string(FileAccess.get_file_as_string(path))
	if j is Dictionary:
		var se = (j as Dictionary).get("settings", {})
		if se is Dictionary:
			return str((se as Dictionary).get("lang", ""))
	return ""


## Langue du système si le jeu la connaît (« fr_FR » -> fr), sinon chaîne vide.
static func system_language() -> String:
	var l := OS.get_locale_language().to_lower()
	return l if CODES.has(l) else ""


## Passe dans une langue (un code inconnu donne le français) et charge sa table.
static func use(c: String) -> void:
	code = c if CODES.has(c) else "fr"
	_t = {}
	_n = {}
	if code == "fr":
		return
	var path := "%s%s.json" % [DIR, code]
	if not FileAccess.file_exists(path):
		push_warning("Langue %s : table %s introuvable, textes en français." % [code, path])
		return
	var d = JSON.parse_string(FileAccess.get_file_as_string(path))
	if d is Dictionary:
		var tt = (d as Dictionary).get("t", {})
		var nn = (d as Dictionary).get("n", {})
		_t = tt if tt is Dictionary else {}
		_n = nn if nn is Dictionary else {}
	else:
		push_warning("Langue %s : table illisible (%s), textes en français." % [code, path])


static func is_fr() -> bool:
	return code == "fr"


## Dossier de la banque de voix de la radio, dans la langue en cours (une banque par langue : audio/radio/<code>/voices.wav).
static func voice_dir(c: String = "") -> String:
	return "res://audio/radio/%s/" % (code if c == "" else c)


## La radio parle dans la langue en cours (une banque de voix existe pour elle) ; sinon elle n'a que son texte.
static func has_voices() -> bool:
	return FileAccess.file_exists(voice_dir() + "voices.wav")


## Nom de la langue en cours, dans cette langue.
static func name_of(c: String = "") -> String:
	return str(NAMES.get(code if c == "" else c, c))


## Met un nom en minuscules au milieu d'une phrase (« difficulté vétéran ») — sauf en allemand, où les noms gardent leur majuscule.
static func lower(s: String) -> String:
	return s if code == "de" else s.to_lower()


# ---------------------------------------------------------------- textes

## Traduction d'un texte français (le texte lui-même en français, ou sans traduction).
static func t(s: String) -> String:
	if code == "fr":
		return s
	var v = _t.get(s)
	if v is String and v != "":
		return str(v)
	return s


## Indice de la forme de pluriel pour n (0 : singulier). Français : 0 et 1 sont au singulier ; russe : trois formes (1, 2-4, 5+).
static func plural_index(count: int) -> int:
	var k := absi(count)
	match code:
		"fr":
			return 0 if k < 2 else 1
		"ru":
			var m10 := k % 10
			var m100 := k % 100
			if m10 == 1 and m100 != 11:
				return 0
			if m10 >= 2 and m10 <= 4 and (m100 < 12 or m100 > 14):
				return 1
			return 2
	return 0 if k == 1 else 1


## Texte avec pluriel : `one` est le gabarit français au singulier (la clé), `many` au pluriel ; `count` choisit la forme.
## Exemple : Lang.n("%d civil perdu", "%d civils perdus", k) % k
static func n(one: String, many: String, count: int) -> String:
	if code != "fr":
		var f = _n.get(one)
		if f is Array and not (f as Array).is_empty():
			var forms: Array = f
			return str(forms[mini(plural_index(count), forms.size() - 1)])
	return one if absi(count) < 2 else many


# ---------------------------------------------------------------- données

## Traduit en place les textes d'un arbre de données (dictionnaires et tableaux d'un fichier JSON). `kind` : nom du fichier de
## data/lang/schema.json ; seules les valeurs texte des clés qu'il cite sont traduites (identifiants et nombres restent tels quels).
static func data(kind: String, tree):
	if code == "fr":
		return tree
	if not _schema_loaded:
		_schema_loaded = true
		var d = JSON.parse_string(FileAccess.get_file_as_string(DIR + "schema.json"))
		_schema = d if d is Dictionary else {}
	var keys = _schema.get(kind)
	if keys is Array:
		_walk(tree, keys)
	return tree


static func _walk(node, keys: Array) -> void:
	if node is Dictionary:
		var dict: Dictionary = node
		for k in dict.keys():
			var v = dict[k]
			if v is String:
				if keys.has(k):
					dict[k] = t(v)
			elif v is Array:
				var arr: Array = v
				if keys.has(k):
					for i in arr.size():
						if arr[i] is String:
							arr[i] = t(arr[i])
				_walk(arr, keys)
			elif v is Dictionary:
				_walk(v, keys)
	elif node is Array:
		for e in (node as Array):
			if e is Dictionary or e is Array:
				_walk(e, keys)


# ---------------------------------------------------------------- nombres et dates

## Nombre entier avec séparateur des milliers de la langue.
static func thousands(v: int) -> String:
	var sep: String = THOUSANDS.get(code, " ")
	var s := str(absi(v))
	var out := ""
	while s.length() > 3:
		out = sep + s.substr(s.length() - 3) + out
		s = s.substr(0, s.length() - 3)
	return ("-" if v < 0 else "") + s + out


## Remplace le point décimal par la virgule dans les langues qui l'écrivent ainsi (toutes sauf l'anglais).
static func dec(s: String) -> String:
	return s if code == "en" else s.replace(".", ",")


## Rang en toutes lettres abrégées : 1er, 2e (fr) ; 1st, 2nd, 3rd, 4th (en) ; 1.º (es) ; 1-е (ru) ; 1. (de).
static func ordinal(k: int) -> String:
	match code:
		"en":
			var m100 := k % 100
			if m100 >= 11 and m100 <= 13:
				return "%dth" % k
			match k % 10:
				1:
					return "%dst" % k
				2:
					return "%dnd" % k
				3:
					return "%drd" % k
			return "%dth" % k
		"es":
			return "%d.º" % k
		"ru":
			return "%d-е" % k
		"de":
			return "%d." % k
	return "1er" if k == 1 else "%de" % k


## « 2026-11-23 » -> « 23 novembre 2026 » (« 23 nov. » si short), dans la langue en cours.
static func date(iso: String, short: bool = false) -> String:
	var p := iso.split("-")
	if p.size() != 3 or not p[1].is_valid_int() or not p[2].is_valid_int():
		return iso
	var mi := clampi(int(p[1]) - 1, 0, 11)
	var d := int(p[2])
	var mo: String = (MONTHS_SHORT if short else MONTHS)[code][mi]
	match code:
		"en":
			return "%s %d" % [mo, d] if short else "%s %d, %s" % [mo, d, p[0]]
		"es":
			return "%d %s" % [d, mo] if short else "%d de %s de %s" % [d, mo, p[0]]
		"ru":
			return "%d %s" % [d, mo] if short else "%d %s %s г." % [d, mo, p[0]]
		"de":
			return "%d. %s" % [d, mo] if short else "%d. %s %s" % [d, mo, p[0]]
	return "%d %s" % [d, mo] if short else "%d%s %s %s" % [d, "er" if d == 1 else "", mo, p[0]]
