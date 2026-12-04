# Exercício 1 — Inventário mínimo do pacote socket

Execução: `python3 inventario_sockets.py`

## Output

```
familia=AF_INET tipo=SOCK_STREAM timeout=None
familia=AF_INET tipo=SOCK_DGRAM timeout=None
familia=AF_INET6 tipo=SOCK_STREAM timeout=None
familia=AF_INET6 tipo=SOCK_DGRAM timeout=None
```

O timeout default `None` significa que o socket é bloqueante e não tem limite de tempo.

## Justificativa técnica

**Por que TCP e UDP exigem estruturas de código diferentes:** o TCP (`SOCK_STREAM`) é orientado a conexão. O servidor usa `bind`, `listen` e `accept`, e o `accept` cria um socket novo para cada cliente. Os dados formam um fluxo contínuo de bytes, sem divisão entre mensagens. O UDP (`SOCK_DGRAM`) não tem conexão: um único socket usa `recvfrom` e `sendto`, cada mensagem é um datagrama independente, e não há garantia de entrega nem de ordem.

**Impacto nos próximos exercícios:** os exercícios com UDP precisam de timeout e de numerar as mensagens para detectar perdas. Os exercícios com TCP e HTTP precisam de `listen`/`accept`, de threads para atender vários clientes e de um jeito de delimitar as mensagens (por exemplo, `Content-Length`). Como o timeout default é `None`, ele precisa ser definido explicitamente com `settimeout()`.
