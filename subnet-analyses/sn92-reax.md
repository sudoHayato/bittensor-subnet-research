# SN92 REAX

**Estado (2026-12-06/07): NÃO PARA ORÇAMENTO PEQUENO**

## Links oficiais
- GitHub: https://github.com/reaxlabs/reax-subnet
- Site: https://reax.co/
- Taostats: https://taostats.io/subnets/92

## Métricas (snapshot 2026-12-06, TAO = €145,72)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,5166 TAO (€75,28) |
| Burn agora / -7d / -14d (TAO) | 0,5039 / 0,5000 / 0,5000 |
| Mineiros (UIDs sem validator permit) / a ganhar | 251 / 233 |
| Mediana bruta do mineiro a ganhar | €12,01/dia |
| Top 10 / top 20 UIDs (quota da emissão) | 54% / 68% |
| Coldkeys únicas / top 1 coldkey / top 5 coldkeys | 143 / 25% / 53% |
| Sobrevivência de UIDs novos ~10d / ~17d | 100% / 94% |
| Coldkeys novas (ausentes há 14d): nº / quota emissão | 24 / 6% |
| Hotkeys recentes de coldkeys conhecidas: nº / quota emissão | 12 / 5% |
| Coorte coldkeys novas @-7d: sobrevive / ganha / chega à mediana | 100% / 82% / 55% |

## Hardware / requisitos (fonte oficial)
- NVIDIA GPU >=24 GB (s1-fast; Blackwell 32GB only for new Blink) / 48-96 GB for s1-pro; 4 cores/32 GB RAM  
  Fonte: `reaxlabs/reax-subnet docs/MINER.md`
- Custos recorrentes / notas: NVIDIA GPU ≥24 GB (48–96 GB para s1-pro); 4 cores / 32 GB RAM.

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Na chain é amigável para novos (novos ≈ mediana, 94% sobrevivem), mas exige GPU NVIDIA de 24–96 GB e registo ~€75.

Evidência registada na baseline: Newcomer-friendly on chain (fresh=median, 94% survive) but needs 24-96GB NVIDIA GPU + EUR75 reg.

---
Dados: [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.
