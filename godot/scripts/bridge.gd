extends Node

var tcp_client: StreamPeerTCP

func _ready():
	tcp_client = StreamPeerTCP.new()
	# Connect to the Python server (127.0.0.1 on port 5005)
	var error = tcp_client.connect_to_host("127.0.0.1", 5005)
	if error == OK:
		print("[GODOT] Attempting to connect to Python server...")
	else:
		print("[GODOT] Connection failed to start. Error code: ", error)

func _process(_delta):
	if tcp_client == null:
		return
		
	# You MUST poll the TCP client every frame to update its status
	tcp_client.poll()
	
	var status = tcp_client.get_status()
	
	# Check if we just successfully connected
	if status == StreamPeerTCP.STATUS_CONNECTED:
		# If we are connected and haven't sent our message yet
		if not get_meta("message_sent", false):
			send_hello()
			set_meta("message_sent", true)

func send_hello():
	if tcp_client.get_status() == StreamPeerTCP.STATUS_CONNECTED:
		var message = "Hello from Godot!"
		# put_utf8_string sends the string over the network
		tcp_client.put_utf8_string(message)
		print("[GODOT] Sent to Python: ", message)
