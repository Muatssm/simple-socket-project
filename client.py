import socket

HEADER = 64
DISCONNECT_MSSSAGE = "!DISCONNECT"
FORMAT = "utf-8"
PORT = 5050
SERVER = "192.168.56.1"
ADDR = (SERVER, PORT)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.connect(ADDR)

def send(msg: str):
    message = msg.encode(FORMAT)
    send_length = len(message)
    send_length = str(send_length).encode(FORMAT)
    send_length += b" " * (HEADER - len(send_length))
    server.send(send_length)
    server.send(message)

while True:
    msg = input("")
    send(msg)
