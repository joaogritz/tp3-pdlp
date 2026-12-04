import socket

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(("127.0.0.1", 50007))
print("servidor UDP em 127.0.0.1:50007", flush=True)

while True:
    data, (ip, porta) = s.recvfrom(65535)
    print(f"origem={ip}:{porta} tamanho={len(data)} bytes", flush=True)
    s.sendto(data, (ip, porta))
