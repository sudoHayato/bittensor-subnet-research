# SN28 SayGM

**Estado (2026-12-06/07): AMARELO: custo não verificado**

## Links oficiais
- GitHub: https://github.com/taostat/gm-miner
- Site: https://saygm.com/
- Taostats: https://taostats.io/subnets/28

## Métricas (snapshot 2026-12-06, TAO = €145,72)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,1973 TAO (€28,75) |
| Burn agora / -7d / -14d (TAO) | 0,1973 / 0,1973 / 0,1973 |
| Mineiros (UIDs sem validator permit) / a ganhar | 244 / 121 |
| Mediana bruta do mineiro a ganhar | €31,41/dia |
| Top 10 / top 20 UIDs (quota da emissão) | 37% / 54% |
| Coldkeys únicas / top 1 coldkey / top 5 coldkeys | 195 / 7% / 24% |
| Sobrevivência de UIDs novos ~10d / ~17d | 100% / 100% |
| Coldkeys novas (ausentes há 14d): nº / quota emissão | 43 / 25% |
| Hotkeys recentes de coldkeys conhecidas: nº / quota emissão | 11 / 12% |
| Coorte coldkeys novas @-7d: sobrevive / ganha / chega à mediana | 100% / 55% / 36% |

## Hardware / requisitos (fonte oficial)
- miners supply own upstream provider API keys (Anthropic/OpenAI/...) + Phala Cloud TDX deployment (tdx.medium 2vCPU/4GiB)  
  Fonte: `taostat/gm-miner README`
- Custos recorrentes / notas: Chaves de API de providers upstream próprias + Phala Cloud TDX (tdx.medium 2 vCPU / 4 GiB).

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Na chain, as coldkeys novas sobrevivem 100%, mas só ~55% ganham e ~36% chegam à mediana. O mineiro paga a capacidade de API dos providers (Anthropic/OpenAI/...) e o deploy em Phala; a margem não é verificável.

Evidência registada na baseline: Fresh coldkeys survive 100% and earn ~EUR6/day, but miners fund upstream provider API capacity (Anthropic/OpenAI/...) + Phala deploy; margin unverifiable.

---
Dados: [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.
