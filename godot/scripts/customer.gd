extends CharacterBody3D

@export var speed = 3.0
var target_position: Vector3
var is_walking: bool = false

func _ready():
	# By default, don't walk until a target is set
	target_position = global_position

func _physics_process(delta):
	# Apply gravity
	if not is_on_floor():
		velocity.y -= ProjectSettings.get_setting("physics/3d/default_gravity") * delta

	if is_walking:
		var direction = target_position - global_position
		direction.y = 0 
		
		# If we reached the target, stop walking
		if direction.length() < 0.1:
			is_walking = false
			velocity.x = 0
			velocity.z = 0
			# Trigger the "Arrived" logic
			_on_arrived_at_seat()
		else:
			velocity.x = direction.normalized().x * speed
			velocity.z = direction.normalized().z * speed

	move_and_slide()

# Call this function when we spawn the customer to tell them where to go
func walk_to(new_target: Vector3):
	target_position = new_target
	is_walking = true

func _on_arrived_at_seat():
	print("[CUSTOMER] I have arrived at my seat and am waiting for my order.")
	
func react_to_service(success: bool):
	if success:
		print("[CUSTOMER] Yum! Great drink. Leaving happy.")
	else:
		print("[CUSTOMER] This is wrong! Leaving angry.")

	# Walk toward the exit corner
	walk_to(Vector3(4.0, 0.0, 4.0))

	# Remove from scene after walking away
	await get_tree().create_timer(3.5).timeout
	queue_free()
