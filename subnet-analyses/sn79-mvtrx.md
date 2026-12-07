# SN79 MVTRX

**Estado (2026-12-06/07): CONDICIONAL (teste barato, só com estratégia de trading com edge)**

## Links oficiais
- GitHub: https://github.com/taos-im/sn-79
- Site: https://mvtrx.ai
- X: https://x.com/mvtrx_79
- Taostats: https://taostats.io/subnets/79

## Métricas (snapshot 2026-12-06, TAO = €145,72)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,0778 TAO (€11,34) |
| Burn agora / -7d / -14d (TAO) | 0,0759 / 0,0587 / 0,1144 |
| Mineiros (UIDs sem validator permit) / a ganhar | 255 / 253 |
| Mediana bruta do mineiro a ganhar | €4,56/dia |
| Top 10 / top 20 UIDs (quota da emissão) | 8% / 15% |
| Coldkeys únicas / top 1 coldkey / top 5 coldkeys | 53 / 17% / 41% |
| Sobrevivência de UIDs novos ~10d / ~17d | 40% / 19% |
| Coldkeys novas (ausentes há 14d): nº / quota emissão | 29 / 36% |
| Hotkeys recentes de coldkeys conhecidas: nº / quota emissão | 147 / 57% |
| Coorte coldkeys novas @-7d: sobrevive / ganha / chega à mediana | 67% / 67% / 33% |

## Hardware / requisitos (fonte oficial)
- min_compute.yml miner: 4 cores, 4 GB RAM, 100 GB disk, no GPU  
  Fonte: `taos-im/sn-79 min_compute.yml`
- Custos recorrentes / notas: Sem APIs pagas. VPS pequeno: CPU 4 cores / 4 GB (min_compute.yml oficial), ~€6–10/mês (estimativa).

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Parcialmente. A pontuação usa uma janela rolante curta (~3 h simuladas) e todos começam com o mesmo capital, e os UIDs de 0–7 dias ganham ~0,95–1,03× a mediana. Mas é um torneio com muita rotação: só ~40% dos UIDs novos sobrevivem ~10 dias e ~19% ~17 dias. No Discord (07/12), a própria equipa diz que grupos que rodam keys têm cerca de 2/3 dos slots e da paga.

Evidência registada na baseline: Rolling ~3 simulated-hour scoring window, weekly new sim configs, equal starting capital; new miners scored from first cycle (FAQ). Tournament: ~28 regs/day, only 40% of fresh UIDs alive after ~10d, 19% after ~17d. Needs real trading edge.

## Discord
Ver [discord-notes/notes.md](../discord-notes/notes.md), #79 mvtrx: mudanças frequentes de pontuação (04/12), versão 0.6.9 (07/12) que retira o making credit em fills perdedores; key nova começa com "De-beta Eligible" a 0 até cobrir books suficientes durante um lookback de 3 h simuladas.

---
Dados: [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.
