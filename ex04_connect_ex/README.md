# Exercício 4 — Falha e diagnóstico com connect_ex()

Execução: `python3 diagnostico_connect_ex.py`

## Output

```
porta aberta: 127.0.0.1:50010 codigo=0 tempo=0.10 ms
porta fechada: 127.0.0.1:50011 codigo=111 tempo=0.03 ms
porta conhecida (631 CUPS): 127.0.0.1:631 codigo=0 tempo=0.05 ms
```

## Justificativa técnica

**Como os códigos indicam o estado da porta:** `0` significa que a conexão foi estabelecida, ou seja, a porta está aberta. `111` (ECONNREFUSED) significa que o host respondeu recusando a conexão, ou seja, não há nada escutando e a porta está fechada; essa resposta é imediata. Se o tempo chegasse ao limite do timeout, a porta estaria filtrada por um firewall ou o host estaria inacessível.

**Por que é melhor que exceções genéricas:** um `except Exception` junta todas as falhas em um único "falhou". O código de retorno diz qual foi a causa (porta fechada, timeout, sem rota). Isso permite um diagnóstico preciso e automatizável e evita tratar como exceção algo que é um resultado esperado.
