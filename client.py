import socket

# Define the host and port of the server we want to connect to
HOST = '127.0.0.1'  # The server's hostname or IP address
PORT = 65432        # The port used by the server

# 1. Create a socket object
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    
    # 2. Connect to the server
    s.connect((HOST, PORT))
    print(f"Connected to server at {HOST}:{PORT}")

    # 3. Send a message to the server
    # The message must be encoded into bytes
    s.sendall(b'Hello, server!')

    # 4. Receive the response from the server
    # 1024 is the buffer size
    data = s.recv(1024)

# Print the server's response (after decoding)
print(f"Server replied: {data.decode()}")