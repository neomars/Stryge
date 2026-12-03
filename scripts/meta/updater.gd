extends Node
## Mise à jour du jeu depuis les Releases GitHub.
##
## Au lancement (une fois par exécution, sauf réglage contraire) et à la demande (écran « Mise à jour », touche G du briefing), le
## jeu lit la dernière Release publiée du dépôt (api.github.com/repos/neomars/Stryge/releases/latest) et compare son numéro à celui
## du jeu (config/version de project.godot, écrit par la compilation d'après l'étiquette). Si elle est plus récente, le joueur peut
## la télécharger sans quitter le jeu. Le fichier de sa plateforme (Windows : .exe ; Linux : .deb ; macOS : .dmg) n'est utilisé qu'après
## contrôle de son empreinte SHA-256, prise dans la réponse de l'API (champ « digest ») ou, à défaut, dans SHA256SUMS.txt de la Release :
##   Windows        le jeu remplace son propre fichier (l'ancien devient « .old », effacé au lancement suivant), puis se relance ;
##   Linux, macOS   le fichier est enregistré dans le dossier Téléchargements puis ouvert (installateur de paquets, image disque) :
##                  l'installation se termine par un geste du joueur.
## Le joueur décide du moment : rien n'est installé ni redémarré sans son clic (une partie en cours n'est jamais interrompue).
## L'empreinte protège d'un fichier abîmé ou altéré en route ; ce n'est pas une signature d'éditeur (les fichiers ne sont pas signés).
##
## Aucune requête n'est faite hors d'un jeu exporté avec fenêtre : ni par l'éditeur, ni par les essais, ni par la compilation
## (voir network_allowed). Le seul serveur contacté est GitHub ; il ne reçoit que le numéro de version du jeu (en-tête User-Agent).
##
## Le nœud est posé sous la racine de l'arbre : il survit aux rechargements de la scène (changement de langue, de secteur...) et un
## téléchargement commencé continue pendant que le joueur passe d'un écran à l'autre. Les écrans s'abonnent au signal `changed`.

const Lang := preload("res://scripts/core/lang.gd")

const API_URL := "https://api.github.com/repos/neomars/Stryge/releases/latest"
const DOWNLOAD_PREFIX := "https://github.com/neomars/Stryge/releases/download/"   # seules adresses de fichiers acceptées
const PAGE_PREFIX := "https://github.com/neomars/Stryge/"
const PAGE_URL := "https://github.com/neomars/Stryge/releases/latest"
const SUMS_NAME := "SHA256SUMS.txt"
const PART_NAME := "stryge-update.part"        # téléchargement en cours (dans le dossier de destination)
const NEW_NAME := "stryge-update.new"          # Windows : nouveau fichier contrôlé, prêt à prendre la place de l'ancien

const IDLE := "idle"                           # rien de fait (ou hors ligne au lancement)
const CHECKING := "checking"
const UP_TO_DATE := "uptodate"
const AVAILABLE := "available"                 # une version plus récente est publiée
const DOWNLOADING := "downloading"
const VERIFYING := "verifying"
const READY := "ready"                         # fichier téléchargé et contrôlé : reste à l'installer
const DONE := "done"                           # installation lancée (voir `note`)
const FAILED := "error"                        # voir `error` et `stage`

signal changed

static var inst: Node = null                   # l'instance posée sous la racine (null tant qu'aucun écran ni lancement ne l'a demandée)

var state := IDLE
var current := ""                              # numéro du jeu en cours (« 1.2.0 »)
var plat := ""                                 # plateforme : windows | linux | macos | "" (essais : modifiable)
var latest: Dictionary = {}                    # parse_release de la dernière Release lue
var asset: Dictionary = {}                     # fichier de la Release pour cette plateforme (vide : aucun)
var expected := ""                             # empreinte SHA-256 attendue (hexadécimal minuscule)
var error := ""                                # message de l'échec (état FAILED, ou hors ligne au lancement)
var stage := ""                                # étape de l'échec : check | download | apply
var note := ""                                 # message de fin (état DONE)
var progress := 0.0                            # 0 à 1 pendant le téléchargement
var got := 0                                   # octets reçus
var total := 0                                 # octets attendus
var saved_path := ""                           # fichier téléchargé (puis contrôlé)
var silent := true                             # vérification au lancement : un échec réseau ne s'affiche pas
var asked := false                             # la vérification du lancement a déjà été demandée
var dev_install := false                       # essais seulement : voir can_install
var _http: HTTPRequest = null
var _want_check := false
var _fallback_dir := false                     # Windows : le dossier du jeu n'est pas modifiable, on télécharge ailleurs
var _last_emit := 0


func _init() -> void:
	name = "StrygeUpdater"
	current = current_version()
	plat = platform()
	set_process(false)


func _ready() -> void:
	if _want_check:
		_want_check = false
		check(silent)


func _exit_tree() -> void:
	if inst == self:
		inst = null


# ---------------------------------------------------------------- fonctions pures (essayées sans réseau)

## Numéro du jeu en cours, tel que l'écrit la compilation dans project.godot.
static func current_version() -> String:
	return str(ProjectSettings.get_setting("application/config/version", "0"))


## « v1.4.0-beta1 » -> {ok, nums: [1, 4, 0], pre: "beta1"} ; « V2 » -> nums [2] ; les métadonnées après « + » sont ignorées.
## Un texte qui ne commence pas (après le « v ») par un chiffre n'est pas un numéro : ok est faux.
static func parse_version(s: String) -> Dictionary:
	var t := s.strip_edges()
	if t.begins_with("v") or t.begins_with("V"):
		t = t.substr(1)
	var nums: Array = []
	var i := 0
	var n := t.length()
	while i < n:
		var j := i
		while j < n and _is_digit(t.unicode_at(j)):
			j += 1
		if j == i:
			break
		nums.append(int(t.substr(i, j - i)))
		i = j
		if i + 1 < n and t.unicode_at(i) == 46 and _is_digit(t.unicode_at(i + 1)):      # « . » suivi d'un chiffre : composante suivante
			i += 1
		else:
			break
	if nums.is_empty():
		return {"ok": false, "nums": [], "pre": ""}
	var rest := t.substr(i)
	var plus := rest.find("+")
	if plus >= 0:
		rest = rest.substr(0, plus)
	return {"ok": true, "nums": nums, "pre": rest.lstrip("-._ ").strip_edges()}


static func _is_digit(c: int) -> bool:
	return c >= 48 and c <= 57


## -1, 0 ou 1 selon que `a` est plus ancienne, égale ou plus récente que `b`. Les nombres se comparent un à un (1.10 > 1.9 ; 1.3 = 1.3.0) ;
## à nombres égaux, une version suffixée (« -beta1 », « -rc2 ») précède la version sans suffixe, et les suffixes se comparent « naturellement »
## (beta2 < beta10). Un numéro illisible est plus ancien que tout numéro lisible.
static func compare(a: String, b: String) -> int:
	var pa := parse_version(a)
	var pb := parse_version(b)
	if not pa["ok"] or not pb["ok"]:
		if pa["ok"]:
			return 1
		if pb["ok"]:
			return -1
		return 0
	var na: Array = pa["nums"]
	var nb: Array = pb["nums"]
	for i in maxi(na.size(), nb.size()):
		var x: int = na[i] if i < na.size() else 0
		var y: int = nb[i] if i < nb.size() else 0
		if x != y:
			return 1 if x > y else -1
	var sa: String = pa["pre"]
	var sb: String = pb["pre"]
	if sa == sb:
		return 0
	if sa == "":
		return 1
	if sb == "":
		return -1
	return _natural(sa.to_lower(), sb.to_lower())


## Ordre « naturel » de deux suffixes : les groupes de chiffres se comparent comme des nombres, le reste comme du texte.
static func _natural(a: String, b: String) -> int:
	var ca := _chunks(a)
	var cb := _chunks(b)
	for i in mini(ca.size(), cb.size()):
		var x: String = ca[i]
		var y: String = cb[i]
		if x == y:
			continue
		if x.is_valid_int() and y.is_valid_int():
			if x.to_int() != y.to_int():
				return 1 if x.to_int() > y.to_int() else -1
		else:
			return 1 if x > y else -1
	if ca.size() == cb.size():
		return 0
	return 1 if ca.size() > cb.size() else -1


static func _chunks(s: String) -> Array:
	var out: Array = []
	var cur := ""
	var digit := false
	for i in s.length():
		var d := _is_digit(s.unicode_at(i))
		if cur != "" and d != digit:
			out.append(cur)
			cur = ""
		cur += s[i]
		digit = d
	if cur != "":
		out.append(cur)
	return out


## Plateforme du jeu en cours : windows | linux | macos, ou chaîne vide (Web, mobiles...).
static func platform() -> String:
	match OS.get_name():
		"Windows":
			return "windows"
		"Linux":
			return "linux"
		"macOS":
			return "macos"
	return ""


## Adresse d'un fichier de Release acceptée : celle des fichiers de ce dépôt, en HTTPS, rien d'autre.
static func valid_url(url: String) -> bool:
	return url.to_lower().begins_with(DOWNLOAD_PREFIX.to_lower())


## Ce que le jeu retient d'une Release GitHub (réponse de l'API) : {ok, skip, tag, version, title, date, page, assets}.
## `skip` : brouillon ou préversion (jamais proposés). `ok` faux sans `skip` : numéro de version illisible.
static func parse_release(rel: Dictionary) -> Dictionary:
	var out := {"ok": false, "skip": false, "tag": "", "version": "", "title": "", "date": "", "page": PAGE_URL, "assets": []}
	if bool(rel.get("draft", false)) or bool(rel.get("prerelease", false)):
		out["skip"] = true
		return out
	var tag := str(rel.get("tag_name", "")).strip_edges()
	if not parse_version(tag)["ok"]:
		return out
	out["tag"] = tag
	out["version"] = tag.substr(1) if (tag.begins_with("v") or tag.begins_with("V")) else tag
	out["title"] = str(rel.get("name", ""))
	out["date"] = str(rel.get("published_at", "")).substr(0, 10)
	var page := str(rel.get("html_url", ""))
	if page.to_lower().begins_with(PAGE_PREFIX.to_lower()):
		out["page"] = page
	var list: Array = []
	var raw = rel.get("assets", [])
	if raw is Array:
		for a in raw:
			if a is Dictionary:
				var nm := str(a.get("name", ""))
				var url := str(a.get("browser_download_url", ""))
				if nm != "" and url != "":
					list.append({"name": nm, "url": url, "size": int(a.get("size", 0)), "digest": str(a.get("digest", ""))})
	out["assets"] = list
	out["ok"] = true
	return out


## Fichier de la Release pour la plateforme : .exe (Windows), .deb (Linux), .dmg (macOS) ; à égalité, celui qui porte le numéro de version
## dans son nom. Dictionnaire vide si la Release n'a rien pour cette plateforme (ou si l'adresse n'est pas celle du dépôt).
static func pick_asset(assets: Array, platform_name: String, version: String = "") -> Dictionary:
	var ext := ""
	match platform_name:
		"windows":
			ext = ".exe"
		"linux":
			ext = ".deb"
		"macos":
			ext = ".dmg"
	if ext == "":
		return {}
	var best: Dictionary = {}
	var best_score := -1
	for a in assets:
		var nm := str(a["name"]).to_lower()
		if not nm.ends_with(ext) or not valid_url(str(a["url"])):
			continue
		var score := 1
		if version != "" and nm.contains(version.to_lower()):
			score += 2
		if platform_name == "windows" and nm.contains("windows"):
			score += 1
		if score > best_score:
			best = a
			best_score = score
	return best


static func is_hex64(s: String) -> bool:
	if s.length() != 64:
		return false
	for i in 64:
		var c := s.unicode_at(i)
		if not ((c >= 48 and c <= 57) or (c >= 97 and c <= 102)):
			return false
	return true


## Empreinte SHA-256 annoncée par l'API pour un fichier (« sha256:… »), en minuscules ; chaîne vide si absente ou mal formée.
static func digest_of(a: Dictionary) -> String:
	var d := str(a.get("digest", "")).strip_edges().to_lower()
	if d.begins_with("sha256:"):
		d = d.substr(7)
	return d if is_hex64(d) else ""


## SHA256SUMS.txt (« empreinte  nom » ou « empreinte *nom », une ligne par fichier) -> {nom: empreinte en minuscules}.
static func parse_sums(text: String) -> Dictionary:
	var out: Dictionary = {}
	for raw in text.split("\n", false):
		var line := raw.strip_edges()
		if line.length() < 66:
			continue
		var h := line.substr(0, 64).to_lower()
		if not is_hex64(h):
			continue
		var rest := line.substr(64).strip_edges()
		if rest.begins_with("*"):
			rest = rest.substr(1)
		if rest != "":
			out[rest] = h
	return out


## Vrai si le fichier existe et que son SHA-256 est celui attendu.
static func verify_file(path: String, expected_hex: String) -> bool:
	if not is_hex64(expected_hex.to_lower()) or not FileAccess.file_exists(path):
		return false
	return FileAccess.get_sha256(path).to_lower() == expected_hex.to_lower()


## Message pour un échec de requête (code `result` de HTTPRequest).
static func net_error(result: int) -> String:
	match result:
		HTTPRequest.RESULT_TIMEOUT:
			return Lang.t("GitHub ne répond pas (délai dépassé).")
		HTTPRequest.RESULT_TLS_HANDSHAKE_ERROR:
			return Lang.t("Connexion sécurisée à GitHub impossible (certificat, ou date et heure du système).")
	return Lang.t("Connexion à GitHub impossible (réseau ou pare-feu).")


## Le jeu peut-il joindre GitHub ? Seulement exporté (jamais depuis l'éditeur, donc jamais pendant les essais ni la compilation), avec
## fenêtre (pas --headless), avec un vrai profil (pas --noprofile ni pilote automatique) et sans --noupdate.
static func network_allowed(profile, args: Dictionary) -> bool:
	if not OS.has_feature("template"):
		return false
	if DisplayServer.get_name() == "headless" or args.has("noupdate") or args.has("autopilot") or args.has("noprofile"):
		return false
	return profile != null and str(profile.path) != ""


## Le jeu peut-il s'installer lui-même ? Un jeu exporté, et un fichier de la Release pour sa plateforme. (`dev_install` : les essais
## montrent l'écran tel qu'il est dans un jeu exporté ; le jeu ne l'active jamais.)
func can_install() -> bool:
	return (OS.has_feature("template") or dev_install) and not asset.is_empty()


## Dossier où est enregistré le fichier : celui du jeu sous Windows (même disque, pour le remplacer d'un coup), sinon Téléchargements.
func target_dir() -> String:
	if plat == "windows" and not _fallback_dir:
		return OS.get_executable_path().get_base_dir()
	var d := OS.get_system_dir(OS.SYSTEM_DIR_DOWNLOADS)
	if d == "":
		d = OS.get_user_data_dir()
	return d


# ---------------------------------------------------------------- instance partagée, lancement

## L'instance partagée, créée au besoin et posée sous la racine (elle survit aux rechargements de la scène).
static func ensure() -> Node:
	if inst != null and is_instance_valid(inst):
		return inst
	var tree := Engine.get_main_loop() as SceneTree
	if tree == null:
		return null
	var u: Node = (load("res://scripts/meta/updater.gd") as GDScript).new()
	inst = u
	tree.root.add_child.call_deferred(u)
	return u


## Au lancement du jeu : efface les restes d'une mise à jour, puis fait une seule vérification par exécution si le réglage
## « update_check » du profil le permet (oui par défaut). Sans effet quand le réseau n'est pas permis (voir network_allowed).
static func startup(profile, args: Dictionary) -> void:
	if not network_allowed(profile, args):
		return
	cleanup()
	var u = ensure()
	if u == null or u.asked:
		return
	u.asked = true
	if bool(profile.settings.get("update_check", true)):
		u.check(true)


## Efface les fichiers de travail d'une mise à jour passée : l'ancien jeu renommé « .old » (Windows), téléchargements interrompus.
static func cleanup() -> void:
	if not OS.has_feature("template"):
		return
	var exe := OS.get_executable_path()
	var dirs: Array = [exe.get_base_dir()]
	var dl := OS.get_system_dir(OS.SYSTEM_DIR_DOWNLOADS)
	if dl != "" and dl != exe.get_base_dir():
		dirs.append(dl)
	for d in dirs:
		for f in [PART_NAME, NEW_NAME]:
			var p: String = str(d).path_join(str(f))
			if FileAccess.file_exists(p):
				DirAccess.remove_absolute(p)
	if platform() == "windows" and FileAccess.file_exists(exe + ".old"):
		DirAccess.remove_absolute(exe + ".old")        # échoue tant que l'ancien jeu tourne encore : sans conséquence, réessayé au lancement suivant


# ---------------------------------------------------------------- vérification

## Cherche la dernière Release. `quiet` : au lancement, un échec réseau (hors ligne) ne s'affiche pas.
func check(quiet: bool = false) -> void:
	if state == CHECKING or state == DOWNLOADING or state == VERIFYING:
		return
	silent = quiet
	if not is_inside_tree():
		_want_check = true                      # le nœud vient d'être créé : la requête part dès qu'il est dans l'arbre
		return
	stage = "check"
	error = ""
	_set_state(CHECKING)
	_http = _new_http(15.0)
	_http.request_completed.connect(_on_check_done)
	var err := _http.request(API_URL, _headers("application/vnd.github+json"))
	if err != OK:
		_fail(net_error(HTTPRequest.RESULT_CANT_CONNECT), true)


func _on_check_done(result: int, code: int, _h: PackedStringArray, body: PackedByteArray) -> void:
	_drop_http()
	if result != HTTPRequest.RESULT_SUCCESS:
		_fail(net_error(result), true)
		return
	handle_check(code, body.get_string_from_utf8())


## Réponse de l'API (code HTTP et texte) : met l'état à jour. Publique : les essais la nourrissent sans réseau.
func handle_check(code: int, text: String) -> void:
	if code == 404:
		_fail(Lang.t("Aucune version n'est publiée pour l'instant."))
		return
	if code == 403 or code == 429:
		_fail(Lang.t("Limite de requêtes GitHub atteinte : réessayez plus tard."))
		return
	if code != 200:
		_fail(Lang.t("GitHub n'a pas répondu comme prévu (code %d).") % code)
		return
	var parser := JSON.new()
	if parser.parse(text) != OK or not (parser.data is Dictionary):
		_fail(Lang.t("La réponse de GitHub est illisible."))
		return
	apply_release(parser.data)


## Compare la Release au jeu en cours : AVAILABLE si elle est plus récente, sinon UP_TO_DATE.
func apply_release(rel: Dictionary) -> void:
	var info := parse_release(rel)
	if bool(info["skip"]):
		latest = {}
		asset = {}
		_set_state(UP_TO_DATE)
		return
	if not bool(info["ok"]):
		_fail(Lang.t("La réponse de GitHub est illisible."))
		return
	latest = info
	asset = pick_asset(info["assets"], plat, str(info["version"]))
	expected = ""
	error = ""
	_set_state(AVAILABLE if compare(str(info["tag"]), current) > 0 else UP_TO_DATE)


# ---------------------------------------------------------------- téléchargement

## Télécharge le fichier de la Release (état AVAILABLE, ou nouvelle tentative après un échec de téléchargement).
func download() -> void:
	if not (state == AVAILABLE or (state == FAILED and stage != "check" and not latest.is_empty())):
		return
	if asset.is_empty() or not can_install():
		_fail(Lang.t("Cette version n'a pas de fichier pour votre système : ouvrez sa page GitHub."), false, "download")
		return
	error = ""
	stage = "download"
	expected = digest_of(asset)
	if expected != "":
		_start_download()
		return
	# pas d'empreinte dans la réponse de l'API : celle de SHA256SUMS.txt (même Release)
	var sums := {}
	for a in latest.get("assets", []):
		if str(a["name"]) == SUMS_NAME and valid_url(str(a["url"])):
			sums = a
	if sums.is_empty():
		_fail(Lang.t("Empreinte SHA-256 introuvable : mise à jour refusée."), false, "download")
		return
	_set_state(DOWNLOADING)
	_http = _new_http(20.0)
	_http.request_completed.connect(_on_sums_done)
	if _http.request(str(sums["url"]), _headers("text/plain")) != OK:
		_fail(net_error(HTTPRequest.RESULT_CANT_CONNECT), false, "download")


func _on_sums_done(result: int, code: int, _h: PackedStringArray, body: PackedByteArray) -> void:
	_drop_http()
	if result != HTTPRequest.RESULT_SUCCESS:
		_fail(net_error(result), false, "download")
		return
	expected = str(parse_sums(body.get_string_from_utf8()).get(str(asset["name"]), "")) if code == 200 else ""
	if expected == "":
		_fail(Lang.t("Empreinte SHA-256 introuvable : mise à jour refusée."), false, "download")
		return
	_start_download()


func _start_download() -> void:
	var dir := target_dir()
	saved_path = dir.path_join(PART_NAME)
	got = 0
	total = int(asset.get("size", 0))
	progress = 0.0
	_http = _new_http(0.0)
	_http.download_file = saved_path
	_http.download_chunk_size = 262144
	if total > 0:
		_http.body_size_limit = total + 65536    # un fichier bien plus gros que l'annonce n'est pas le bon
	_http.request_completed.connect(_on_download_done)
	_set_state(DOWNLOADING)
	if _http.request(str(asset["url"]), _headers("application/octet-stream")) != OK:
		_fail(net_error(HTTPRequest.RESULT_CANT_CONNECT), false, "download")
		return
	set_process(true)


func _process(_dt: float) -> void:
	if state != DOWNLOADING or _http == null:
		set_process(false)
		return
	var now := Time.get_ticks_msec()
	if now - _last_emit < 120:
		return
	_last_emit = now
	got = _http.get_downloaded_bytes()
	var t := _http.get_body_size()
	total = t if t > 0 else int(asset.get("size", 0))
	progress = clampf(float(got) / float(total), 0.0, 1.0) if total > 0 else 0.0
	changed.emit()


func _on_download_done(result: int, code: int, _h: PackedStringArray, _body: PackedByteArray) -> void:
	_drop_http()
	set_process(false)
	if result == HTTPRequest.RESULT_DOWNLOAD_FILE_CANT_OPEN or result == HTTPRequest.RESULT_DOWNLOAD_FILE_WRITE_ERROR:
		if plat == "windows" and not _fallback_dir:
			_fallback_dir = true                  # dossier du jeu protégé (Program Files...) : on télécharge dans Téléchargements
			_start_download()
			return
		_remove_part()
		_fail(Lang.t("Impossible d'enregistrer le fichier téléchargé."), false, "download")
		return
	if result != HTTPRequest.RESULT_SUCCESS:
		_remove_part()
		_fail(net_error(result), false, "download")
		return
	if code != 200:
		_remove_part()
		_fail(Lang.t("Le téléchargement a échoué (code %d).") % code, false, "download")
		return
	_verify()


## Contrôle l'empreinte puis range le fichier : Windows, « stryge-update.new » à côté du jeu ; ailleurs, le nom d'origine dans Téléchargements.
func _verify() -> void:
	_set_state(VERIFYING)
	if is_inside_tree():
		await get_tree().process_frame                    # « Vérification » s'affiche avant que le calcul fige la fenêtre un instant
	if not verify_file(saved_path, expected):
		_remove_part()
		_fail(Lang.t("Le fichier téléchargé ne correspond pas à son empreinte SHA-256 : il a été supprimé."), false, "download")
		return
	var final := saved_path.get_base_dir().path_join(NEW_NAME if plat == "windows" else str(asset["name"]))
	if DirAccess.rename_absolute(saved_path, final) != OK:
		_remove_part()
		_fail(Lang.t("Impossible d'enregistrer le fichier téléchargé."), false, "download")
		return
	saved_path = final
	progress = 1.0
	_set_state(READY)


## Abandonne le téléchargement en cours (la Release reste proposée).
func cancel() -> void:
	if state != DOWNLOADING:
		return
	_drop_http()
	set_process(false)
	_remove_part()
	error = ""
	_set_state(AVAILABLE)


# ---------------------------------------------------------------- installation

## Installe le fichier contrôlé (état READY). `save` : appelée juste avant un redémarrage (enregistrement du profil).
func apply(save: Callable = Callable()) -> void:
	if state != READY:
		return
	stage = "apply"
	if plat == "windows":
		await _apply_windows(save)
	else:
		_open_saved()


## Remplace `exe` par `new_file` : l'ancien fichier devient « exe.old » (un fichier qui tourne peut être renommé, pas écrasé), le nouveau
## prend son nom. Au moindre échec, l'ancien est remis en place. Retourne OK ou le code d'erreur de Godot.
static func swap_files(exe: String, new_file: String) -> int:
	var old := exe + ".old"
	if FileAccess.file_exists(old):
		DirAccess.remove_absolute(old)
	var err := DirAccess.rename_absolute(exe, old)
	if err != OK:
		return err
	err = DirAccess.rename_absolute(new_file, exe)
	if err != OK:
		DirAccess.rename_absolute(old, exe)               # retour en arrière : le jeu reste intact
		return err
	return OK


## Windows : l'ancien fichier du jeu (qui tourne) est renommé « .old », le nouveau prend sa place, puis le jeu se relance. En cas
## d'échec le jeu est remis tel quel. Si le fichier a dû être téléchargé ailleurs (dossier du jeu protégé), on le montre au joueur.
func _apply_windows(save: Callable) -> void:
	var exe := OS.get_executable_path()
	if saved_path.get_base_dir() != exe.get_base_dir():
		OS.shell_show_in_file_manager(saved_path)
		note = Lang.t("Le dossier du jeu est protégé en écriture : le nouveau fichier est dans le dossier Téléchargements ; copiez-le à la place de l'ancien.")
		_set_state(DONE)
		return
	var err := swap_files(exe, saved_path)
	if err != OK:
		_fail(Lang.t("Impossible de remplacer le fichier du jeu (code %d) : le dossier est peut-être protégé.") % err, false, "apply")
		return
	if save.is_valid():
		save.call()
	note = Lang.t("Mise à jour installée : le jeu redémarre.")
	_set_state(DONE)
	OS.create_process(exe, OS.get_cmdline_args())
	if is_inside_tree():
		await get_tree().create_timer(0.8).timeout
		get_tree().quit()


## Linux, macOS : ouvre le paquet (.deb) ou l'image disque (.dmg) avec le programme du système.
func _open_saved() -> void:
	var err := OS.shell_open(saved_path)
	if err != OK:
		OS.shell_show_in_file_manager(saved_path)
		_fail(Lang.t("Le système n'a pas pu ouvrir le fichier (code %d). Il est dans le dossier Téléchargements.") % err, false, "apply")
		return
	note = Lang.t("Fichier ouvert : terminez l'installation, puis relancez le jeu.")
	_set_state(DONE)


## Nouvelle tentative après un échec : le téléchargement ou l'installation selon l'étape, sinon une nouvelle recherche.
func retry() -> void:
	if state != FAILED:
		return
	if stage == "apply" and not saved_path.is_empty() and FileAccess.file_exists(saved_path):
		error = ""
		_set_state(READY)
	elif stage == "download" and not latest.is_empty():
		download()
	else:
		check(false)


## Ouvre la page de la Release (ou la page des versions du dépôt).
func open_page() -> void:
	OS.shell_open(str(latest.get("page", PAGE_URL)))


# ---------------------------------------------------------------- outils

func _headers(accept: String) -> PackedStringArray:
	return PackedStringArray(["User-Agent: Stryge/%s" % current, "Accept: %s" % accept, "X-GitHub-Api-Version: 2022-11-28"])


func _new_http(timeout: float) -> HTTPRequest:
	var h := HTTPRequest.new()
	h.timeout = timeout
	h.use_threads = true
	add_child(h)
	return h


func _drop_http() -> void:
	if _http != null:
		if is_instance_valid(_http):
			_http.cancel_request()
			if _http.get_parent() == self:
				remove_child(_http)
			_http.queue_free()
		_http = null


func _remove_part() -> void:
	if saved_path != "" and FileAccess.file_exists(saved_path):
		DirAccess.remove_absolute(saved_path)


func _set_state(s: String) -> void:
	state = s
	changed.emit()


## Passe en erreur. `network` : échec de connexion ; pendant la vérification du lancement il n'est pas montré (on retombe sur IDLE).
func _fail(msg: String, network: bool = false, at: String = "check") -> void:
	_drop_http()
	set_process(false)
	error = msg
	stage = at
	if silent and network and at == "check":
		_set_state(IDLE)
		return
	_set_state(FAILED)
