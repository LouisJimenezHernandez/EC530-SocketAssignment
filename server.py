import socket
import threading

HOST = "127.0.0.1"
PORT = 65432

clients = {}
connections = []


def broadcast(message, sender_conn=None):
    for conn in connections:
        if conn != sender_conn:
            conn.sendall(message.encode())


def handle_client(conn):
    username = conn.recv(1024).decode()
    clients[conn] = username
    connections.append(conn)

    broadcast(f"{username} joined the chat.")

    while True:
        try:
            data = conn.recv(1024)
            if not data:
                break

            message = f"{username}: {data.decode()}"
            broadcast(message, conn)

        except:
            break

    connections.remove(conn)
    broadcast(f"{username} left the chat.")
    conn.close()


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()

    print("Server running...")

    while True:
        conn, addr = s.accept()
        print("Connected:", addr)

        thread = threading.Thread(target=handle_client, args=(conn,))
        thread.start()