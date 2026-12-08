# SN18 Zeus

**Estado (2026-12-08): RED FLAG** — ver [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md).

**Veredicto:** 95% para o vencedor. Newcomers ganham ~€0,9–1,2/dia; registo €141 → payback ~230 dias. Duas coldkeys novas que ganham ~€300/dia são as vencedoras, não o newcomer típico.

## Coortes (coldkeys novas)

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 2 | 1,00/1,00/1,00/1,00 | €1,27/€1,00/€0,88/€0,69 | €0,95 / €0,95 / €0,95 | €0,88 / €0,73 / €1,02 | 0,18 | 0 |
| ~20 d | 2 | 1,00/1,00/1,00/— | €267,55/€200,04/€322,90/— | €304,38 / €152,35 / €456,40 | €265,12 / €137,45 / €392,79 | 0,38 | 0 |
| ~10 d | 1 | 1,00/1,00/—/— | €0,96/€0,48/—/— | €0,70 / €0,70 / €0,70 | €0,67 / €0,67 / €0,67 | 0,65 | 0 |

## Tendências (−30 / −20 / −10 / hoje)

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 892 | 773 | 1190 | 1096 |
| Registo (€) | 141,14 | 141,14 | 141,14 | 141,14 |
| Imunidade (dias) | 9,10 | 9,10 | 9,10 | 9,10 |
| top10 / top20 | 0,96 / 0,99 | 0,97 / 0,99 | 0,99 / 0,99 | 0,98 / 0,99 |
| ck1 / ck5 | 0,38 / 0,96 | 0,26 / 0,96 | 0,62 / 0,94 | 0,56 / 0,94 |
| Coldkeys / UIDs a ganhar | 19 / 26 | 21 / 28 | 26 / 33 | 25 / 32 |
| MinerBurned (−30/−20/−10/0 d) | 0,016 | 0,441 | 0,000 | 0,000 |

Registo em 30 d: mín 0,100 / mediana 1,000 / máx 1,000 TAO, coeficiente de variação 0,34. Rotação: 8 UIDs novos em 30 d, 0,00 de coldkeys já presentes (rotação de chaves).

**Código oficial (Orpheus-AI/Zeus):** Previsão meteorológica vs ERA5. `reward.py`/`constants.py`: **o melhor miner leva 95%** (`PERCENTAGE_GOING_TO_WINNER = 0.95`), o resto 5% em escala logarítmica. `burn_manager.py` aplica burns do dono definidos remotamente. min_compute: CPU 4c/16 GB.

**Atividade da equipa (30 d):** 1 commit, último 23/11; release v2.1.5 (23/11). Sem issues abertas sobre scoring.

**Custos e líquido:** CX43 (min_compute 4c/16GB). Re-registo amortizado ≈ €0,0/mês. Líquido base / conservador / p25: +€18 / +€10 / +€4. Payback do registo inicial ao ritmo base: ~231 dias.

**Discord:** COMMUNITY: 50% da emissão para uma "Innovation Wallet" (sem resposta); validador ausente desde ~28/11.

---
Dados: [`data/ranking_deep_2026-12-08_derived.json`](../data/ranking_deep_2026-12-08_derived.json). Fonte primária: chain (nó de arquivo) e repo oficial. Não é conselho financeiro.
