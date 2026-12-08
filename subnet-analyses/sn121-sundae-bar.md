# SN121 sundae_bar

**Estado (2026-12-07): RED FLAG (nº 6 no [ranking de 2026-12-08](ranking-2026-12-08.md))**

## Links oficiais
- Repo: https://github.com/sundae-bar/bittensor-subnet (último push 27/11)
- Taostats: https://taostats.io/subnets/121

## Modelo (oficial)
- README: "Emissions accrue to the miner who holds #1 … winner-takes-all by time at the top". O #1 recebe 50% e 50% vai para o UID 0. Entre Challenges, 100% é queimado.
- **Taxa de submissão de 0,05 TAO (€7,09)** por upload. Margem de liderança de 0,01 sobre o melhor score do incumbente.
- Só texto (SKILL.md ≤10 KB).

## Métricas (chain, 2026-12-07 ~23:20–23:45 Lisboa, TAO = €141,69; vetor de incentivo)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,0005 TAO (€0,07) + 0,05 TAO (€7,09) por submissão |
| Imunidade | 5 000 blocos (0,69 d) |
| Miners / com incentivo >0 | 248 / **1** (UID 32, 18,9 d, €629/dia) |
| Burn da emissão dos miners | 51,1% |
| Top1 (UIDs) | 100% |
| Coldkeys únicas (miners) | 158 |
| UIDs novos <10 d: n / % com incentivo | 35 / 0% |
| Coldkeys novas (<~15 d): n / % a ganhar | 40 / 0% |

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Não. É uma competição em que o vencedor leva tudo e há taxa por tentativa. Um novo teria de destronar o líder por mais de 0,01.

**Veredicto: RED FLAG.**

## Discord
Ver [discord-notes/notes.md](../discord-notes/notes.md). [COMMUNITY] pergunta sobre multi-hotkey e cópia dos bundles públicos do top 10. O README diz que há gates anti-cópia; o desenho é winner-takes-all.

---
Dados: [`data/ranking_2026-12-08_derived.json`](../data/ranking_2026-12-08_derived.json), [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.
