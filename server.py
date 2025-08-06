import socket
import threading
import time

HEADER = 64
DISCONNECT_MSSSAGE = "!DISCONNECT"
FORMAT = "utf-8"
PORT = 5050
SERVER = socket.gethostbyname(socket.gethostname())
ADDR = (SERVER, PORT)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(ADDR)

def handle_client(conn, addr):
    connect = True

    while connect:
        length_msg = conn.recv(HEADER).decode(FORMAT)
        if length_msg:
            length_msg = int(length_msg)
            msg = conn.recv(length_msg).decode(FORMAT)

            if msg == DISCONNECT_MSSSAGE:
                print(f"[{addr}] disconnected from server...")
                connect = False
                continue

            print(f"{addr} {msg}")

    conn.close()
        
        

def start():
    server.listen()
    print(f"[LISTENING] server is listening on {ADDR}...")
    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()
        print(f"[NEW CONNECTION] the number of clients are connected now is {threading.active_count() - 1}")
    

print("[STARTING] server is starting...")
start()