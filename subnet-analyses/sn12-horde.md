# SN12 Horde

**Estado (2026-12-06/07): A ANALISAR (candidata CPU barato, ainda sem veredicto de newcomer)**

## Links oficiais
- GitHub: https://github.com/backend-developers-ltd/ComputeHorde/
- Site: https://horde-ecosystem.com
- Taostats: https://taostats.io/subnets/12

## Métricas (snapshot 2026-12-06, TAO = €145,72)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,0005 TAO (€0,07) |
| Mineiros (UIDs sem validator permit) / a ganhar | 54 / 7 |
| Mediana bruta do mineiro a ganhar | €9,89/dia |
| Top 10 / top 20 UIDs (quota da emissão) | 100% / 100% |
| Coldkeys únicas / top 1 coldkey / top 5 coldkeys | 14 / 100% / 100% |
| Sobrevivência de UIDs novos ~10d / ~17d | 79% / 0% |
| Coldkeys novas (ausentes há 14d): nº / quota emissão | 12 / 0% |
| Hotkeys recentes de coldkeys conhecidas: nº / quota emissão | 0 / 0% |
| Coorte coldkeys novas @-7d: sobrevive / ganha / chega à mediana | 100% / 0% / 0% |

## Hardware / requisitos (fonte oficial)
- CPU; a confirmar.

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Ainda não avaliado a fundo com o critério de moats, mas os números da chain são um mau sinal: só 54 UIDs de mineiros, dos quais 7 ganham, a top 1 coldkey tem 100% da emissão dos mineiros e nenhuma coldkey nova da coorte de -7d estava a ganhar. No Discord (03/12, bot de config da equipa), as classes de executor passam a 8c/16GB = 50 e 4c/8GB = 50, portanto CPU pequeno conta; o miner de referência não é incentivado e tem de bater a baseline.

## Discord
Ver [discord-notes/notes.md](../discord-notes/notes.md).

---
Dados: [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.
