# SN81 Reliquary

**Estado (2026-12-08): RED FLAG** — ver [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md).

**Veredicto:** 2 GPUs 24 GB (~€296/mês) e newcomers com mediana €0 hoje; MinerBurned 1,0→0 há 4 dias (regime novo, reavaliar daqui a 2 semanas).

## Coortes (coldkeys novas)

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 3 | 1,00/1,00/1,00/1,00 | €4,76/€0,00/€0,00/€32,25 | €0,00 / €0,00 / €19,11 | €11,30 / €5,65 / €31,93 | 0,67 | 1 |
| ~20 d | 2 | 1,00/1,00/1,00/— | €0,02/€0,00/€0,00/— | €0,00 / €0,00 / €0,00 | €1,12 / €0,56 / €1,68 | 0,69 | 1 |
| ~10 d | 2 | 1,00/1,00/—/— | €0,00/€0,21/—/— | €0,00 / €0,00 / €0,00 | €7,07 / €3,53 / €10,60 | 0,48 | 1 |

## Tendências (−30 / −20 / −10 / hoje)

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 210 | 230 | 480 | 163 |
| Registo (€) | 0,07 | 0,07 | 0,07 | 0,07 |
| Imunidade (dias) | 1,50 | 1,50 | 1,50 | 1,50 |
| top10 / top20 | 0,40 / 0,56 | 0,42 / 0,61 | 0,64 / 0,86 | 0,60 / 0,72 |
| ck1 / ck5 | 0,35 / 0,85 | 0,27 / 0,72 | 0,19 / 0,67 | 0,28 / 0,77 |
| Coldkeys / UIDs a ganhar | 9 / 91 | 16 / 78 | 17 / 67 | 26 / 74 |
| MinerBurned (−30/−20/−10/0 d) | 0,903 | 0,887 | 0,759 | 0,000 |

Registo em 30 d: mín 0,001 / mediana 0,001 / máx 0,001 TAO, coeficiente de variação 0,11. Rotação: 82 UIDs novos em 30 d, 0,56 de coldkeys já presentes (rotação de chaves).

**Código oficial (reliquadotai/reliquary):** Rollouts de RL (Qwen3-4B) com provas GRAIL em GPU (`docs/mining.md`: 1–2 GPUs ≥24 GB; referência = GPUs separadas para geração e prova). Score por **EMA com α≈0,027 por janela** (rampa lenta, ~72 janelas); slots não usados queimam. MinerBurned passou de ~0,9–1,0 para **0 há ~4 dias** — regime novo, dados de ganho ainda não refletem.

**Atividade da equipa (30 d):** 913 commits, último 08/12 (mudança constante). Sem issues abertas sobre scoring.

**Custos e líquido:** 2x RTX 3090 RunPod community $0.22/h. Re-registo amortizado ≈ €0,0/mês. Líquido base / conservador / p25: −€229 / −€296 / −€296.

**Discord:** COMMUNITY: só 10% da emissão para a tarefa base; GPU.

---
Dados: [`data/ranking_deep_2026-12-08_derived.json`](../data/ranking_deep_2026-12-08_derived.json). Fonte primária: chain (nó de arquivo) e repo oficial. Não é conselho financeiro.
