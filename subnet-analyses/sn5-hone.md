# SN5 Hone

**Estado (2026-12-06/07): RED FLAG**

## Links oficiais
- GitHub: https://github.com/hone-subnet-org/hone-subnet
- Site: https://honedashboard.com
- Taostats: https://taostats.io/subnets/5

## Métricas (snapshot 2026-12-06, TAO = €145,72)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,1969 TAO (€28,70) |
| Burn agora / -7d / -14d (TAO) | 0,1945 / 0,3840 / 0,2387 |
| Mineiros (UIDs sem validator permit) / a ganhar | 245 / 239 |
| Mediana bruta do mineiro a ganhar | €20,16/dia |
| Top 10 / top 20 UIDs (quota da emissão) | 7% / 14% |
| Coldkeys únicas / top 1 coldkey / top 5 coldkeys | 32 / 18% / 58% |
| Sobrevivência de UIDs novos ~10d / ~17d | 61% / 25% |
| Coldkeys novas (ausentes há 14d): nº / quota emissão | 15 / 8% |
| Hotkeys recentes de coldkeys conhecidas: nº / quota emissão | 107 / 46% |
| Coorte coldkeys novas @-7d: sobrevive / ganha / chega à mediana | 21% / 21% / 0% |

## Hardware / requisitos (fonte oficial)
- demo miner needs LLM API (Amazon Bedrock key) + public TCP port; pays per-task LLM cost  
  Fonte: `hone-subnet-org/hone-subnet docs/DEMO_MINER.md`
- Custos recorrentes / notas: Demo miner precisa de chave LLM (Amazon Bedrock) + porta TCP pública; custo LLM por tarefa.

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Não. 75–79% dos UIDs novos são removidos em 10–17 dias; top 10 coldkeys = 82%. Precisa de API LLM paga por tarefa. No Discord, a comunidade aponta a vantagem de custo de quem tem vários slots.

Evidência registada na baseline: 75-79% of fresh UIDs pruned within 10-17d; needs paid LLM API per task; top10 coldkeys 82%.

---
Dados: [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.
