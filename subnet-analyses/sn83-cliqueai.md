# SN83 CliqueAI

**Estado (2026-12-06/07): RED FLAG**

## Links oficiais
- GitHub: https://github.com/toptensor/CliqueAI
- Site: https://cliqueai.toptensor.ai/
- Taostats: https://taostats.io/subnets/83

## Métricas (snapshot 2026-12-06, TAO = €145,72)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,1000 TAO (€14,57) |
| Burn agora / -7d / -14d (TAO) | 0,1000 / 0,1000 / 0,1000 |
| Mineiros (UIDs sem validator permit) / a ganhar | 248 / 238 |
| Mediana bruta do mineiro a ganhar | €8,34/dia |
| Top 10 / top 20 UIDs (quota da emissão) | 13% / 22% |
| Coldkeys únicas / top 1 coldkey / top 5 coldkeys | 22 / 30% / 94% |
| Sobrevivência de UIDs novos ~10d / ~17d | 86% / 10% |
| Coldkeys novas (ausentes há 14d): nº / quota emissão | 15 / 0% |
| Hotkeys recentes de coldkeys conhecidas: nº / quota emissão | 0 / 0% |
| Coorte coldkeys novas @-7d: sobrevive / ganha / chega à mediana | 86% / 29% / 0% |

## Hardware / requisitos (fonte oficial)
- min_compute.yml (template-like): 4 cores/16 GB RAM, GPU required:false; no API  
  Fonte: `toptensor/CliqueAI min_compute.yml`
- Custos recorrentes / notas: min_compute.yml tipo template: 4 cores / 16 GB, sem GPU.

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Não. Top 5 coldkeys = 94% da emissão; coldkeys novas ganham 0 (33% a ganhar); o dono admitiu self-mining; último commit do repositório em julho de 2026.

Evidência registada na baseline: Top5 coldkeys 94% of emission; fresh coldkeys earn 0 (33% earning); owner admitted self-mining; stale repo.

---
Dados: [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.
