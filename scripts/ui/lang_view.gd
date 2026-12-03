extends RefCounted
## Choix de la langue : une ligne par langue, écrite dans cette langue (chacun reconnaît la sienne sans rien lire d'autre).
## Un choix enregistre la langue dans le profil, puis recharge la scène : tous les textes, y compris ceux des fichiers de données,
## sont refaits dans la nouvelle langue. L'écran n'est ouvert qu'au briefing et au débriefing : aucune partie en cours n'est perdue.

const Lang := preload("res://scripts/core/lang.gd")
const UiKit := preload("res://scripts/ui/ui_kit.gd")

var scr                                     # Screens
var ctx
var _buttons: Dictionary = {}               # code de langue -> bouton à bascule


func setup(p_scr, p_ctx) -> void:
	scr = p_scr
	ctx = p_ctx


func build(v: VBoxContainer) -> void:
	v.add_child(UiKit.label(Lang.t("LANGUE"), 30, UiKit.MAIN, HORIZONTAL_ALIGNMENT_CENTER))
	var what := UiKit.label(Lang.t("Le jeu est rechargé dans la langue choisie ; votre progression est conservée."), 14, UiKit.DIM, HORIZONTAL_ALIGNMENT_CENTER)
	what.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	what.custom_minimum_size = Vector2(560, 0)
	v.add_child(what)
	v.add_child(UiKit.hline())
	for i in Lang.CODES.size():
		var c: String = Lang.CODES[i]
		var row := HBoxContainer.new()
		row.alignment = BoxContainer.ALIGNMENT_CENTER
		v.add_child(row)
		var b := Button.new()
		b.text = "%d   %s" % [i + 1, Lang.NAMES[c]]
		b.toggle_mode = true
		b.focus_mode = Control.FOCUS_NONE
		b.custom_minimum_size = Vector2(340, 52)
		b.add_theme_font_size_override("font_size", 20)
		b.set_pressed_no_signal(c == Lang.code)
		b.pressed.connect(_pick.bind(c))
		row.add_child(b)
		_buttons[c] = b
	v.add_child(UiKit.hline())
	var note := UiKit.label(Lang.t("Les voix de la radio sont enregistrées en français ; dans les autres langues, la radio s'affiche en texte seulement."), 13, UiKit.DIM, HORIZONTAL_ALIGNMENT_CENTER)
	note.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	note.custom_minimum_size = Vector2(560, 0)
	v.add_child(note)
	var bar := HBoxContainer.new()
	bar.alignment = BoxContainer.ALIGNMENT_CENTER
	v.add_child(bar)
	var hint := UiKit.label(Lang.t("1 à %d  ·  choisir la langue") % Lang.CODES.size(), 12, UiKit.DIM)
	hint.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	bar.add_child(hint)
	var back := UiKit.button(Lang.t("Fermer   (Échap)"), Callable(scr, "close_lang"), 220.0)
	bar.add_child(back)
	back.grab_focus()


func _pick(c: String) -> void:
	if c == Lang.code:
		scr.close_lang()
		return
	scr.game.set_language(c)


func handle_key(ev: InputEventKey) -> bool:
	var n: int = ev.keycode - KEY_1
	if n < 0 or n >= Lang.CODES.size():
		n = ev.keycode - KEY_KP_1
	if n >= 0 and n < Lang.CODES.size():
		_pick(str(Lang.CODES[n]))
		return true
	return false
