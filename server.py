import socket

# Define the host (IP address) and port
HOST = '127.0.0.1'  # Standard loopback interface address (localhost)
PORT = 65432        # Port to listen on (non-privileged ports are > 1023)

# 1. Create a socket object
# AF_INET specifies the address family (IPv4)
# SOCK_STREAM specifies the socket type (TCP)
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    
    # 2. Bind the socket to the address and port
    s.bind((HOST, PORT))
    print(f"Server is listening on {HOST}:{PORT}")

    # 3. Listen for incoming connections
    # The number 1 is the maximum number of queued connections
    s.listen(1)

    # 4. Accept a new connection
    # This is a blocking call - it waits until a client connects
    conn, addr = s.accept()
    
    # Use a 'with' block for the connection to ensure it's closed automatically
    with conn:
        print(f"Connected by {addr}")
        while True:
            # 5. Receive data from the client
            # 1024 is the maximum number of bytes to be received at once
            data = conn.recv(1024)
            
            # If recv returns an empty byte object, the client has closed the connection
            if not data:
                break
            
            # Print the received data (after decoding it from bytes to string)
            print(f"Client says: {data.decode()}")

            # 6. Send a response back to the client
            # The message must be encoded into bytes before sending
            conn.sendall(b'Message received. Thanks!')

print("Connection closed.")