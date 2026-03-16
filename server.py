import socket
from name import HOST, PORT

name = HOST, PORT

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((name))
server.listen(5)

print("Waiting Connect...")

while True:
    conn, addr = server.accept()
    print(f"Tehubung {addr}")

    while True:

        kirim = input("SHELL>")

        if not kirim:
            continue

        if kirim == "exit":
            break

        try:
            conn.sendall(kirim.encode().strip())
            r = conn.recv(4096).decode()
            print(r,end="")
        except Exception as e:
            print(f"Error {e}")

    conn.close()
    server.close()