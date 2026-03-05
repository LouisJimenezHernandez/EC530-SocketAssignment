import socket
import threading

HOST = "127.0.0.1"
PORT = 65432


def receive_messages(sock):
    while True:
        data = sock.recv(1024)
        if not data:
            break
        print("\n" + data.decode())
        print("You: ", end="", flush=True)


def send_messages(sock):
    while True:
        msg = input()
        sock.sendall(msg.encode())


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))

    username = input("Enter username: ")
    s.sendall(username.encode())

    threading.Thread(target=receive_messages, args=(s,), daemon=True).start()
    threading.Thread(target=send_messages, args=(s,), daemon=True).start()

    while True:
        pass