extends PanelContainer

@export var game_manager: Node

@onready var progress_label: Label = $VBoxContainer/ProgressLabel

func _ready():
	# Connect each button's "pressed" signal to a small function
	$VBoxContainer/BoilWaterBtn.pressed.connect(func(): _on_action("boil_water"))
	$VBoxContainer/AddCoffeeBtn.pressed.connect(func(): _on_action("add_coffee"))
	$VBoxContainer/PourBtn.pressed.connect(func(): _on_action("pour"))
	$VBoxContainer/ServeBtn.pressed.connect(_on_serve)
	$VBoxContainer/ResetBtn.pressed.connect(_on_reset)

	# Also listen to GameManager signals to update the label
	if game_manager:
		game_manager.step_completed.connect(_on_step_completed)
		game_manager.drink_served.connect(_on_drink_served)

func _on_action(action_id: String):
	if game_manager == null:
		print("[UI] Error: game_manager is not assigned in Inspector!")
		return
	game_manager.attempt_action(action_id)

func _on_serve():
	if game_manager == null:
		return
	game_manager.serve_drink()

func _on_reset():
	if game_manager == null:
		return
	game_manager.current_step = 0
	_update_label()

func _on_step_completed(_correct: bool):
	_update_label()

func _on_drink_served(_success: bool):
	_update_label()

func _update_label():
	var total = game_manager.recipe.size()
	progress_label.text = "Step: %d/%d" % [game_manager.current_step, total]
