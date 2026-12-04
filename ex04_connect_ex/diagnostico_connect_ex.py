import socket
import time

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.bind(("127.0.0.1", 50010))
servidor.listen()

testes = [
    ("porta aberta", "127.0.0.1", 50010),
    ("porta fechada", "127.0.0.1", 50011),
    ("porta conhecida (631 CUPS)", "127.0.0.1", 631),
]

for nome, host, porta in testes:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(2.0)
    inicio = time.perf_counter()
    codigo = s.connect_ex((host, porta))
    tempo = (time.perf_counter() - inicio) * 1000
    s.close()
    print(f"{nome}: {host}:{porta} codigo={codigo} tempo={tempo:.2f} ms")

servidor.close()
