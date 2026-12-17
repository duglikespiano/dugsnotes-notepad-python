import json
import socket

server = socket.socket()
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # Allow quick restarts
server.bind(("127.0.0.1", 5050))
server.listen()
print("Waiting...")


while True:  # When one client leaves, wait for the next
    conn, addr = server.accept()
    print(f"Connected: {addr}")
    buffer = b""

    while True:
        try:
            data = conn.recv(1024)
        except ConnectionError:  # Client crashed or was cut off
            break
        if not data:  # Client closed normally
            break
        buffer += data

        while b"\n" in buffer:  # One full message is ready
            line, buffer = buffer.split(b"\n", 1)
            msg = json.loads(line)
            print(
                f"{msg['machine']} | {msg['temp']}°C | CPU {msg['cpu']}% | RAM {msg['ram']}%"
            )

    conn.close()
    print(f"Disconnected: {addr}")
