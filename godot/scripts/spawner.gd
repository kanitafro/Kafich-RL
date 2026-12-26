extends Node3D

@export var customer_scene: PackedScene
@export var spawn_interval: float = 5.0
@export var counter_front: Vector3 = Vector3(-1.0, 0.0, -0.8)
@export var game_manager: Node

var time_since_last_spawn: float = 0.0
var customers_spawned: int = 0
var waiting_customers: Array = []

func _ready():
	if game_manager:
		game_manager.drink_served.connect(_on_drink_served)

func _process(delta):
	time_since_last_spawn += delta
	if time_since_last_spawn >= spawn_interval:
		spawn_customer()
		time_since_last_spawn = 0.0

func spawn_customer():
	if customer_scene == null:
		return

	# Don't spawn if all 4 counter slots are occupied
	if waiting_customers.size() >= 4:
		return

	var new_customer = customer_scene.instantiate()
	new_customer.position = global_position
	get_parent().add_child(new_customer)

	var slot_index = customers_spawned % 4
	var spread_x = (slot_index - 1.5) * 1.2
	var seat_position = counter_front + Vector3(spread_x, 0.0, 0.0)

	new_customer.walk_to(seat_position)
	waiting_customers.append(new_customer)
	customers_spawned += 1
	print("[SPAWNER] Spawned customer #", customers_spawned, " → target ", seat_position)

func _on_drink_served(success: bool):
	if waiting_customers.size() > 0:
		var customer = waiting_customers.pop_front()
		if is_instance_valid(customer):
			customer.react_to_service(success)
