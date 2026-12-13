extends CharacterBody3D

@export var speed = 5.0
@export var camera: Camera3D
var target_position: Vector3
var is_moving: bool = false

func _ready():
	# Initialize the target position to where the player starts
	target_position = global_position

func _physics_process(delta):
	# Add gravity so the player stays on the floor
	if not is_on_floor():
		velocity.y -= ProjectSettings.get_setting("physics/3d/default_gravity") * delta

	# If we have a target, move towards it
	if is_moving:
		var direction = target_position - global_position
		direction.y = 0 # Keep movement flat on the XZ plane
		
		# Stop moving if we are close enough to the target
		if direction.length() < 0.1:
			is_moving = false
			velocity.x = 0
			velocity.z = 0
		else:
			velocity.x = direction.normalized().x * speed
			velocity.z = direction.normalized().z * speed

	# Apply the movement
	move_and_slide()

func _unhandled_input(event):
	# Listen for left mouse clicks
	if event is InputEventMouseButton and event.pressed and event.button_index == MOUSE_BUTTON_LEFT:
		if camera:
			# Shoot a ray from the camera through the mouse cursor
			var mouse_pos = get_viewport().get_mouse_position()
			var ray_origin = camera.project_ray_origin(mouse_pos)
			var ray_end = ray_origin + camera.project_ray_normal(mouse_pos) * 1000
			
			# Check what the ray hit
			var space_state = get_world_3d().direct_space_state
			var query = PhysicsRayQueryParameters3D.create(ray_origin, ray_end)
			var result = space_state.intersect_ray(query)
			
			# If it hit the floor (or anything with collision)
			if result:
				target_position = result.position
				is_moving = true
