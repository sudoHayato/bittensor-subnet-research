# SN22 Desearch

**Estado (2026-12-06/07): RED FLAG**

## Links oficiais
- GitHub: https://github.com/datura-ai/desearch
- Site: https://desearch.ai
- Taostats: https://taostats.io/subnets/22

## Métricas (snapshot 2026-12-06, TAO = €145,72)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,0005 TAO (€0,07) |
| Burn agora / -7d / -14d (TAO) | 0,0005 / 0,0218 / 0,0267 |
| Mineiros (UIDs sem validator permit) / a ganhar | 247 / 245 |
| Mediana bruta do mineiro a ganhar | €3,11/dia |
| Top 10 / top 20 UIDs (quota da emissão) | 7% / 12% |
| Coldkeys únicas / top 1 coldkey / top 5 coldkeys | 13 / 18% / 69% |
| Sobrevivência de UIDs novos ~10d / ~17d | 73% / 37% |
| Coldkeys novas (ausentes há 14d): nº / quota emissão | 6 / 23% |
| Hotkeys recentes de coldkeys conhecidas: nº / quota emissão | 186 / 76% |
| Coorte coldkeys novas @-7d: sobrevive / ganha / chega à mediana | 100% / 100% / 100% |

## Hardware / requisitos (fonte oficial)
- APIs de scraping/LLM (ver docs do projeto).

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Não. 13 coldkeys detêm quase todos os UIDs (top 10 coldkeys 96%); hotkeys recentes de coldkeys conhecidas = 76% da emissão; usa GPU para embeddings.

Evidência registada na baseline: 13 coldkeys hold ~all UIDs (top10 coldkeys 96%); GPU embedding; fresh hotkeys of known coldkeys 76% emission.

---
Dados: [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.
