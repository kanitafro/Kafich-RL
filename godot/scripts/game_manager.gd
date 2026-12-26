extends Node

var current_drink: String = "bosanska_kafa"
var recipe: Array = ["boil_water", "add_coffee", "pour"]
var current_step: int = 0

signal step_completed(correct: bool)
signal drink_served(success: bool)

func attempt_action(action_id: String):
	if current_step >= recipe.size():
		print("[GAME] Drink is already finished — press Serve.")
		return

	if action_id == recipe[current_step]:
		current_step += 1
		print("[GAME] Correct step: ", action_id, " (", current_step, "/", recipe.size(), ")")
		step_completed.emit(true)

		if current_step == recipe.size():
			print("[GAME] Drink is ready to serve!")
	else:
		print("[GAME] Wrong step! Expected ", recipe[current_step], ", got ", action_id)
		step_completed.emit(false)

func serve_drink():
	var success = (current_step >= recipe.size())
	if success:
		print("[GAME] Served CORRECT drink — customer is happy.")
	else:
		print("[GAME] Served WRONG/incomplete drink — customer is angry.")

	drink_served.emit(success)
	current_step = 0
