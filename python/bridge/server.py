import socket
import random
import json

# The Server configuration
HOST = '127.0.0.1'  # Localhost (your own computer)
PORT = 5005         # The "door" number we will knock on

def start_server():
    # 1. Create a TCP socket
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # 2. Allow us to reuse the port immediately if we restart the script
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    # 3. Bind the socket to the address and port
    server_socket.bind((HOST, PORT))
    
    # 4. Start listening for connections
    server_socket.listen(1)
    print(f"[SERVER] Listening on {HOST}:{PORT}... Waiting for Godot to connect.")
        
    # Use a buffer to handle partial reads from the TCP stream
    buffer = ""

    while True:
        # 5. Wait for a client (Godot) to connect
        client_socket, client_address = server_socket.accept()
        print(f"[SERVER] Connected to Godot at {client_address}!")

        try:
            while True:
                # 6. Receive data from Godot (1024 bytes at a time)
                data = client_socket.recv(1024)
                if not data:
                    # If data is empty, the client disconnected
                    print("[SERVER] Godot disconnected.")
                    break
                
                buffer += data.decode('utf-8')
                
                # Process every complete message (ending in newline)
                while "\n" in buffer:
                    line, buffer = buffer.split("\n", 1)
                    if not line.strip():
                        continue
                        
                    # Parse the incoming JSON state
                    state = json.loads(line)
                    print(f"[SERVER] Received State: {state}")
                    
                    # Simulate an RL agent making a decision (Random Action 0-9)
                    action = random.randint(0, 9)
                    
                    # Send the action back as JSON
                    reply = {"action": action}
                    client_socket.sendall((json.dumps(reply) + "\n").encode('utf-8'))
                    print(f"[SERVER] Sent Action: {action}")
                
        except ConnectionResetError:
            print("[SERVER] Godot abruptly closed the connection.")
        finally:
            client_socket.close()

if __name__ == "__main__":
    start_server()