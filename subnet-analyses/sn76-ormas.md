# SN76 Ormas

**Estado (2026-12-07): RED FLAG (nº 5 no [ranking de 2026-12-08](ranking-2026-12-08.md))**

## Links oficiais
- Repo: https://github.com/heroncovelabs/ormas-subnet (SDK 0.0.7 a 06/12; commit de 02/12 "prepare scoped external miner reopening")
- Taostats: https://taostats.io/subnets/76

## Modelo (oficial)
- README: "Standard Verified and public-repository Standard Graded are available to qualified external miners **admitted by Ormas**". "Our own miner … stays private. It competes on this same protocol."
- docs/economics.md: os pesos são proporcionais ao USD liquidado (×2 desde 05/10). "**Excess → owner UID**": quando o devido em USD é menor que a emissão, o resto vai para o UID do dono e é queimado.
- FAQ: a runner key tem cap diário de claims 0 até a qualificação ser aprovada.

## Métricas (chain, 2026-12-07 ~23:20–23:45 Lisboa, TAO = €141,69; vetor de incentivo)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,0005 TAO (€0,07) |
| Imunidade | 5 000 blocos (0,69 d) |
| Miners / com incentivo >0 | 250 / 8 |
| **Burn da emissão dos miners** | **93,0%** (`MinerBurned` 0,9302, UID 0 do dono) |
| Incentivo pago a miners não-dono | €67,8/dia (8 miners) |
| Top1 / top10 (UIDs) | 35,6% / 100% |
| Coldkeys únicas (miners) / top5 coldkeys | 78 / 98,5% |
| UIDs novos <10 d: n / % com incentivo / mediana EUR/dia | 9 / 22% / €0 |
| Coldkeys novas (<~15 d): n / % a ganhar / mediana EUR/dia | 10 / 10% / €0 |
| Share do incentivo em coldkeys novas | 6% |

## Hardware / requisitos (fonte oficial)
- Qualquer máquina com Docker + modelos LLM (API). VPS pequeno + créditos LLM; admissão/qualificação pelo operador.

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Não. Quase toda a emissão dos miners é queimada por falta de procura paga, e há admissão controlada pelo operador que também minera. Coortes de novos: 0% a ganhar.

**Veredicto: RED FLAG.**

## Discord
Ver [discord-notes/notes.md](../discord-notes/notes.md). [TEAM] SDK v0.0.6; o slot parece pedir email à equipa. Coerente com o README: admissão de miners externos por qualificação do operador.

---
Dados: [`data/ranking_2026-12-08_derived.json`](../data/ranking_2026-12-08_derived.json), [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.
