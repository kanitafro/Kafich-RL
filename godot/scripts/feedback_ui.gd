extends Control

func _ready():
	# Connect the button signals to our functions
	$HBoxContainer/PraiseBtn.pressed.connect(_on_praise)
	$HBoxContainer/IgnoreBtn.pressed.connect(_on_ignore)
	$HBoxContainer/CriticizeBtn.pressed.connect(_on_criticize)

func _on_praise():
	print("[UI] Manager praised the agent! (+15 Reward)")

func _on_ignore():
	print("[UI] Manager ignored the agent. (0 Reward)")
	
func _on_criticize():
	print("[UI] Manager criticized the agent! (-15 Reward)")
