# Regra permanente: moats e newcomers (2026-12-06)

Custo de registo baixo, hardware mínimo e "parece fácil" **não chegam** para recomendar uma subnet. Há subnets em que mineiros novos com setup limpo são sistematicamente ultrapassados por operadores com dados acumulados, histórico ou infraestrutura já montada, e em que os custos recorrentes (scraping, APIs) superam os ganhos.

Para **todas** as análises de subnets, avaliar sempre:

1. **Moats:** dados acumulados, scores altos/EMA, tempo na subnet, pontuação ponderada por volume/histórico (ler o código de pontuação do validador).
2. **Sobrevivência de newcomers na chain:** emissão/incentivo dos UIDs por idade, sobrevivência/ganho de coortes de coldkeys novas, registos/dia, pruning, hotkeys rotativas de coldkeys conhecidas.
3. **Custos recorrentes escondidos** (APIs, scraping, storage, LLM, bandwidth) para chegar à **mediana**, não ao mínimo.
4. **Concentração da emissão:** top 10/top 20 por UID e por coldkey.
5. **Resposta explícita:** "Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável, ou vai ser comido pelos incumbents?" Se a resposta for "vão comer-te" → **RED FLAG / não recomendada para quem começa do zero**, mesmo que o registo seja barato e o hardware pareça simples.

Preferir subnets onde a vantagem não é quase só "quem chegou primeiro e tem mais dados".

Scripts: [`scripts/snap.py`](../scripts/snap.py), [`scripts/newcomer.py`](../scripts/newcomer.py), [`scripts/newck.py`](../scripts/newck.py).
