import socket

combinacoes = [
    (socket.AF_INET, socket.SOCK_STREAM),
    (socket.AF_INET, socket.SOCK_DGRAM),
    (socket.AF_INET6, socket.SOCK_STREAM),
    (socket.AF_INET6, socket.SOCK_DGRAM),
]

for familia, tipo in combinacoes:
    s = socket.socket(familia, tipo)
    print(f"familia={s.family.name} tipo={s.type.name} timeout={s.gettimeout()}")
    s.close()
