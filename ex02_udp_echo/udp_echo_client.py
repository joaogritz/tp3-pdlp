import socket
import sys

tamanho = int(sys.argv[1]) if len(sys.argv) > 1 else 32

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.settimeout(1.0)

for i in range(1, 11):
    msg = f"{i:02d}".encode().ljust(tamanho, b"x")
    try:
        s.sendto(msg, ("127.0.0.1", 50007))
    except OSError as e:
        print(f"erro ao enviar ID {i}: {e}")

retornados = []
while True:
    try:
        data, _ = s.recvfrom(65535)
        retornados.append(int(data[:2]))
    except socket.timeout:
        break
s.close()

print(f"tamanho={tamanho} bytes")
print(f"IDs retornados: {retornados}")
print(f"IDs perdidos: {sorted(set(range(1, 11)) - set(retornados))}")
