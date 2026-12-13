extends Node

var tcp_client: StreamPeerTCP
var time_since_last_send: float = 0.0
var _buffer: String = "" # Buffer to hold incoming data

func _ready():
	tcp_client = StreamPeerTCP.new()
	var error = tcp_client.connect_to_host("127.0.0.1", 5005)
	if error == OK:
		print("[GODOT] Attempting to connect to Python server...")
	else:
		print("[GODOT] Connection failed to start. Error code: ", error)

func _process(delta):
	if tcp_client == null:
		return
		
	tcp_client.poll()
	var status = tcp_client.get_status()
	
	if status == StreamPeerTCP.STATUS_CONNECTED:
		# 1. Check for incoming bytes from Python
		var available = tcp_client.get_available_bytes()
		if available > 0:
			var data = tcp_client.get_data(available)
			if data[0] == OK:
				# Append bytes to our buffer as a UTF-8 string
				_buffer += data[1].get_string_from_utf8()
				
				# 2. Process every complete line (ending in \n)
				while "\n" in _buffer:
					var parts = _buffer.split("\n", true, 1)
					var line = parts[0]
					_buffer = parts[1] if parts.size() > 1 else ""
					
					if line.strip_edges() == "":
						continue
						
					# Parse the JSON string back into a Godot Dictionary
					var json = JSON.new()
					var parse_error = json.parse(line)
					if parse_error == OK:
						var action_data = json.data
						print("[GODOT] Received Action from Python: ", action_data["action"])
					else:
						print("[GODOT] Failed to parse JSON: ", line)
				
		# 3. Send a mock state to Python every 1 second
		time_since_last_send += delta
		if time_since_last_send >= 1.0:
			send_mock_state()
			time_since_last_send = 0.0

func send_mock_state():
	if tcp_client.get_status() == StreamPeerTCP.STATUS_CONNECTED:
		# Create a dictionary representing the game state
		var state = {
			"drink_order": "latte",
			"step": 3,
			"customer_patience": 0.8,
			"attitude": 50
		}
		
		# Convert dictionary to JSON string and add a newline
		var json_string = JSON.stringify(state) + "\n"
		tcp_client.put_data(json_string.to_utf8_buffer())
