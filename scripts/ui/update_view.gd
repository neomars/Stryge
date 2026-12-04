extends RefCounted
## Écran « Mise à jour » (touche G du briefing) : version installée, recherche d'une version plus récente sur GitHub, téléchargement et
## installation (la logique est dans scripts/meta/updater.gd). L'écran se redessine à chaque changement d'état de l'Updater ; pendant
## un téléchargement, seule la barre de progression bouge (les boutons ne sont pas refaits sous la souris du joueur).

const Lang := preload("res://scripts/core/lang.gd")
const UiKit := preload("res://scripts/ui/ui_kit.gd")
const Updater := preload("res://scripts/meta/updater.gd")

var scr                                     # Screens
var ctx
var upd                                     # Updater (nœud partagé, posé sous la racine)
var _body: VBoxContainer
var _shown := ""                            # état de l'Updater dessiné en ce moment
var _bar: ProgressBar = null
var _bar_label: Label = null
var _primary: Callable = Callable()         # action de la touche Entrée


func setup(p_scr, p_ctx) -> void:
	scr = p_scr
	ctx = p_ctx


func build(v: VBoxContainer) -> void:
	upd = Updater.ensure()
	v.add_child(UiKit.label(Lang.t("MISE À JOUR"), 30, UiKit.MAIN, HORIZONTAL_ALIGNMENT_CENTER))
	v.add_child(UiKit.label(Lang.t("Version installée : %s") % Updater.current_version(), 15, UiKit.DIM, HORIZONTAL_ALIGNMENT_CENTER))
	v.add_child(UiKit.hline())
	_body = VBoxContainer.new()
	_body.add_theme_constant_override("separation", 10)
	_body.custom_minimum_size = Vector2(620, 150)
	v.add_child(_body)
	v.add_child(UiKit.hline())
	var chk := Button.new()
	chk.text = Lang.t("Vérifier au lancement du jeu")
	chk.toggle_mode = true
	chk.focus_mode = Control.FOCUS_NONE
	chk.custom_minimum_size = Vector2(340, 36)
	chk.add_theme_font_size_override("font_size", 16)
	chk.set_pressed_no_signal(bool(ctx.profile.settings.get("update_check", true)))
	chk.toggled.connect(_on_auto_toggled)
	var crow := HBoxContainer.new()
	crow.alignment = BoxContainer.ALIGNMENT_CENTER
	crow.add_child(chk)
	v.add_child(crow)
	var note := UiKit.label(Lang.t("Seul GitHub est contacté, et il ne reçoit que le numéro de version du jeu. Les fichiers ne sont pas signés par un éditeur : leur empreinte SHA-256 est contrôlée avant toute installation."), 13, UiKit.DIM, HORIZONTAL_ALIGNMENT_CENTER)
	note.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	note.custom_minimum_size = Vector2(620, 0)
	v.add_child(note)
	var bar := HBoxContainer.new()
	bar.alignment = BoxContainer.ALIGNMENT_CENTER
	v.add_child(bar)
	bar.add_child(UiKit.button(Lang.t("Fermer   (Échap)"), Callable(scr, "close_update"), 220.0))
	if upd != null:
		upd.changed.connect(_on_changed)
		_redraw()


## Appelée à la fermeture de l'écran : plus d'abonnement au signal.
func close() -> void:
	if upd != null and is_instance_valid(upd) and upd.changed.is_connected(_on_changed):
		upd.changed.disconnect(_on_changed)


func _on_auto_toggled(on: bool) -> void:
	ctx.profile.settings["update_check"] = on
	ctx.profile.save()


func _on_changed() -> void:
	if upd == null or not is_instance_valid(upd) or _body == null or not is_instance_valid(_body):
		return
	if str(upd.state) == _shown and str(upd.state) == Updater.DOWNLOADING and _bar != null:
		_bar.value = upd.progress
		_bar_label.text = _progress_text()
		return
	_redraw()


func handle_key(ev: InputEventKey) -> bool:
	if ev.keycode == KEY_ENTER or ev.keycode == KEY_KP_ENTER:
		if _primary.is_valid():
			_primary.call()
		return true
	return false


# ---------------------------------------------------------------- corps de l'écran, selon l'état

func _redraw() -> void:
	for c in _body.get_children():
		_body.remove_child(c)
		c.queue_free()
	_bar = null
	_bar_label = null
	_primary = Callable()
	var st: String = str(upd.state)
	_shown = st
	var buttons: Array = []                 # [texte, rappel, largeur] ; le premier est l'action de la touche Entrée (sauf Annuler)
	var page_btn := [Lang.t("Voir la page de la version"), Callable(upd, "open_page"), 280.0]
	var latest: Dictionary = upd.latest
	if st == Updater.IDLE:
		if str(upd.error) != "":
			_text(str(upd.error), UiKit.WARN)
		else:
			_text(Lang.t("Aucune recherche faite pour l'instant."), UiKit.DIM)
		buttons.append([Lang.t("Rechercher une mise à jour"), Callable(self, "_check"), 320.0])
	elif st == Updater.CHECKING:
		_text(Lang.t("Recherche d'une nouvelle version…"), UiKit.MAIN)
	elif st == Updater.UP_TO_DATE:
		if latest.is_empty():
			_text(Lang.t("Le jeu est à jour."), UiKit.GOOD)
		else:
			_text(Lang.t("Le jeu est à jour : la dernière version publiée est la %s.") % str(latest.get("version", "")), UiKit.GOOD)
		buttons.append([Lang.t("Rechercher de nouveau"), Callable(self, "_check"), 320.0])
	elif st == Updater.AVAILABLE:
		_text(Lang.t("Version %s disponible, publiée le %s.") % [str(latest.get("version", "")), UiKit.date_fr(str(latest.get("date", "")))], UiKit.GOLD, 20)
		if upd.can_install():
			var a: Dictionary = upd.asset
			_text("%s   (%s)" % [str(a.get("name", "")), _mb(int(a.get("size", 0)))], UiKit.DIM, 14)
			buttons.append([Lang.t("Télécharger et installer"), Callable(upd, "download"), 320.0])
			buttons.append(page_btn)
		else:
			_text(Lang.t("Téléchargement automatique indisponible ici : ouvrez la page de la version."), UiKit.DIM)
			buttons.append(page_btn)
	elif st == Updater.DOWNLOADING:
		_text(Lang.t("Téléchargement de la version %s…") % str(latest.get("version", "")), UiKit.MAIN)
		_bar = ProgressBar.new()
		_bar.show_percentage = false
		_bar.min_value = 0.0
		_bar.max_value = 1.0
		_bar.value = upd.progress
		_bar.custom_minimum_size = Vector2(560, 18)
		_body.add_child(_bar)
		_bar_label = UiKit.label(_progress_text(), 15, UiKit.DIM, HORIZONTAL_ALIGNMENT_CENTER)
		_body.add_child(_bar_label)
		buttons.append([Lang.t("Annuler"), Callable(upd, "cancel"), 220.0])
	elif st == Updater.VERIFYING:
		_text(Lang.t("Vérification de l'empreinte SHA-256…"), UiKit.MAIN)
	elif st == Updater.READY:
		_text(Lang.t("Téléchargé et contrôlé (SHA-256) : %s") % str(upd.asset.get("name", "")), UiKit.GOOD)
		var hint := Lang.t("« Installer » remplace le fichier du jeu par la nouvelle version et relance le jeu ; votre progression est enregistrée avant.")
		if upd.plat == "linux":
			hint = Lang.t("« Installer » ouvre le paquet dans l'installateur de logiciels du système ; terminez l'installation, puis relancez le jeu.")
		elif upd.plat == "macos":
			hint = Lang.t("« Installer » ouvre l'image disque ; glissez Stryge dans Applications, puis relancez le jeu.")
		_text(hint, UiKit.DIM, 14)
		buttons.append([Lang.t("Installer   (Entrée)"), Callable(self, "_install"), 320.0])
		buttons.append(page_btn)
	elif st == Updater.DONE:
		_text(str(upd.note), UiKit.GOOD)
	else:
		_text(str(upd.error), UiKit.WARN)
		buttons.append([Lang.t("Réessayer"), Callable(upd, "retry"), 220.0])
		buttons.append(page_btn)
	if not buttons.is_empty():
		var row := HBoxContainer.new()
		row.alignment = BoxContainer.ALIGNMENT_CENTER
		row.add_theme_constant_override("separation", 14)
		_body.add_child(row)
		for i in buttons.size():
			var b := UiKit.button(str(buttons[i][0]), buttons[i][1], float(buttons[i][2]))
			row.add_child(b)
			if i == 0 and st != Updater.DOWNLOADING:        # Entrée n'annule jamais un téléchargement
				_primary = buttons[i][1]
				b.grab_focus()


func _text(s: String, col: Color, size: int = 17) -> void:
	var l := UiKit.label(s, size, col, HORIZONTAL_ALIGNMENT_CENTER)
	l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	l.custom_minimum_size = Vector2(600, 0)
	_body.add_child(l)


func _check() -> void:
	upd.check(false)


func _install() -> void:
	upd.apply(Callable(ctx.profile, "save"))


## « 52,3 Mo » (« 52.3 MB » en anglais).
func _mb(bytes: int) -> String:
	return Lang.t("%s Mo") % Lang.dec("%.1f" % (float(bytes) / 1048576.0))


func _progress_text() -> String:
	var t: int = int(upd.total)
	if t <= 0:
		return "%d %%" % int(round(float(upd.progress) * 100.0))
	return Lang.t("%d %%   (%s sur %s)") % [int(round(float(upd.progress) * 100.0)), _mb(int(upd.got)), _mb(t)]
