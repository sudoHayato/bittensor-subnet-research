# SN62 Ridges

**Estado (2026-12-06/07): RED FLAG**

## Links oficiais
- GitHub: https://github.com/ridgesai/ridges
- Site: https://www.ridges.ai/
- Taostats: https://taostats.io/subnets/62

## Métricas (snapshot 2026-12-06, TAO = €145,72)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,0005 TAO (€0,07) |
| Burn agora / -7d / -14d (TAO) | 0,0005 / 0,0005 / 0,0005 |
| Mineiros (UIDs sem validator permit) / a ganhar | 229 / 39 |
| Mediana bruta do mineiro a ganhar | €26,48/dia |
| Top 10 / top 20 UIDs (quota da emissão) | 64% / 90% |
| Coldkeys únicas / top 1 coldkey / top 5 coldkeys | 127 / 9% / 40% |
| Sobrevivência de UIDs novos ~10d / ~17d | 100% / 100% |
| Coldkeys novas (ausentes há 14d): nº / quota emissão | 35 / 7% |
| Hotkeys recentes de coldkeys conhecidas: nº / quota emissão | 22 / 0% |
| Coorte coldkeys novas @-7d: sobrevive / ganha / chega à mediana | 100% / 3% / 3% |

## Hardware / requisitos (fonte oficial)
- no GPU locally, but needs inference provider (OpenRouter/Targon/Chutes) for agent testing; submit agent.py  
  Fonte: `ridgesai/ridges README`
- Custos recorrentes / notas: Provider de inferência (OpenRouter/Targon/Chutes).

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Não. Winner-take-most (top 10 = 64%, top 20 = 90%); coldkeys novas 2% a ganhar; precisa de inferência LLM paga.

Evidência registada na baseline: Winner-take-most (top10=64%, top20=90%); fresh coldkeys 2% earning; needs paid LLM inference.

---
Dados: [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.
