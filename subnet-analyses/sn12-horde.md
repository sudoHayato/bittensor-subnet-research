# SN12 Horde

**Estado (2026-12-07): RED FLAG (nº 7 no [ranking de 2026-12-08](ranking-2026-12-08.md)). Antes (2026-12-06/07): A ANALISAR.**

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

## Refresh 2026-12-07 (chain ~23:20–23:45 Lisboa, TAO = €141,69; vetor de incentivo)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,0005 TAO (€0,07) |
| Imunidade | 1 466 blocos (0,20 d) |
| **Burn da emissão dos miners** | **99,4%** (`MinerBurned` 0,9937) |
| Incentivo na coldkey do dono | 99,4% (6 UIDs) |
| Pago a miners não-dono | **€2,0/dia no total**, para 1 miner |
| UIDs novos <10 d: n / % com incentivo | 35 / 0% |
| Coldkeys novas: n / % a ganhar | 12 / 0% |

Código oficial (último push 03/12): `compute_horde/executor_class.py` tem as classes `always_on__cpu__8c__16gb`, `always_on__cpu__4c__8gb` e `always_on__cpu__2c__4gb` (esta adicionada a 24/11). Os defaults em `validator/.../settings.py` (`DYNAMIC_EXECUTOR_CLASS_WEIGHTS`) dão GPU 98 / CPU 8c 1; as classes CPU 4c e 2c nem aparecem. Os pesos são "dynamic", configuráveis por validador; o valor ao vivo não foi verificado. A alegação no Discord ([TEAM, bot de config], 03/12) de 8c/16GB = 50 e 4c/8GB = 50 **não está confirmada no código**.

**Veredicto: RED FLAG.** Mesmo que as classes CPU contem, a emissão dos miners está praticamente toda queimada no dono.

## Hardware / requisitos (fonte oficial)
- CPU; a confirmar.

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Avaliação de 06/12 (ver refresh 2026-12-07 acima, que conclui RED FLAG). Os números da chain são um mau sinal: só 54 UIDs de mineiros, dos quais 7 ganham, a top 1 coldkey tem 100% da emissão dos mineiros e nenhuma coldkey nova da coorte de -7d estava a ganhar. No Discord (03/12, bot de config da equipa), as classes de executor passam a 8c/16GB = 50 e 4c/8GB = 50, portanto CPU pequeno conta; o miner de referência não é incentivado e tem de bater a baseline.

## Discord
Ver [discord-notes/notes.md](../discord-notes/notes.md).

---
Dados: [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.
