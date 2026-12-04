# Exercício 2 — UDP: servidor echo + cliente

Execução:
```bash
python3 udp_echo_server.py        # terminal 1
python3 udp_echo_client.py 32     # terminal 2 (argumento = tamanho da mensagem em bytes)
```

## Evidências

`server_log.txt`: IP de origem, porta de origem e tamanho de cada datagrama recebido.
`client_log.txt`: IDs retornados e perdidos para cada tamanho testado.

| Tamanho | Retornados | Perdidos |
|---|---|---|
| 32 B | 1–10 | nenhum |
| 1400 B | 1–10 | nenhum |
| 8192 B | 1–10 | nenhum |
| 65507 B | 1, 2, 3, 4, 5, 6, 9 | 7, 8, 10 |
| 65508 B | nenhum | todos (erro `Message too long` no envio) |

## Justificativa técnica

**Confiabilidade e ordem:** com mensagens grandes, alguns datagramas se perderam sem que o cliente ou o servidor recebessem qualquer erro: o buffer de recepção do servidor encheu e o sistema descartou os pacotes. Acima de 65507 bytes, o datagrama nem chega a ser enviado. O UDP não garante entrega nem ordem. A ordem pareceu correta aqui só porque o teste foi feito em loopback. Quem detectou as perdas foi a própria aplicação, com IDs e timeout.

**Relevância em sistemas reais:** o UDP é usado onde a baixa latência importa mais do que a entrega garantida (DNS, VoIP, jogos, streaming). Nesses sistemas a aplicação precisa tratar perdas por conta própria (numeração, timeout, retransmissão) e usar mensagens pequenas.
