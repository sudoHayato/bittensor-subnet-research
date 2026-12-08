# SN19 blockmachine

**Estado (2026-12-08): FORA DO FILTRO (hardware)** — ver [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md).

**Veredicto:** Os newcomers ganham bem (mediana hoje €20/dia, 100% vivos), mas exige nós archive/full (TB, banda) e registo €141; top-5 por chain leva 90%.

## Coortes (coldkeys novas)

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 1 | 1,00/1,00/1,00/— | €0,00/€10,43/€4,54/— | €15,14 / €15,14 / €15,14 | €7,31 / €7,31 / €7,31 | 4,31 | 0 |
| ~20 d | 5 | 1,00/1,00/1,00/— | €8,51/€21,51/€22,18/— | €3,53 / €0,72 / €23,11 | €17,15 / €4,43 / €103,45 | 2,94 | 0 |
| ~10 d | 4 | 1,00/1,00/—/— | €0,00/€26,12/—/— | €28,22 / €22,83 / €105,66 | €11,21 / €10,47 / €55,53 | 3,58 | 0 |

## Tendências (−30 / −20 / −10 / hoje)

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 2979 | 3074 | 3059 | 2994 |
| Registo (€) | 141,14 | 141,14 | 141,14 | 141,14 |
| Imunidade (dias) | 3,00 | 3,00 | 3,00 | 3,00 |
| top10 / top20 | 0,85 / 0,99 | 0,91 / 0,99 | 0,79 / 0,97 | 0,89 / 0,98 |
| ck1 / ck5 | 0,21 / 0,59 | 0,26 / 0,70 | 0,21 / 0,55 | 0,22 / 0,64 |
| Coldkeys / UIDs a ganhar | 24 / 24 | 27 / 27 | 34 / 35 | 29 / 30 |
| MinerBurned (−30/−20/−10/0 d) | 0,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 1,000 / mediana 1,000 / máx 1,231 TAO, coeficiente de variação 0,03. Rotação: 23 UIDs novos em 30 d, 0,00 de coldkeys já presentes (rotação de chaves).

**Código oficial (taostat/blockmachine-validator, taostat/blockmachine-miner):** Miners correm nós RPC (archive/full). Paga ~90% aos 5 melhores archive por chain e 10% aos 10 melhores full nodes (top-N). Hardware real (TB de disco, banda): fora do filtro.

**Atividade da equipa (30 d):** validator 8 + miner 13 commits, último 07/12; 2 releases (v0.3.3 a 07/12). Sem issues abertas sobre scoring.

**Custos e líquido:** archive/full nodes, multi-TB: fora do filtro. Re-registo amortizado ≈ €0,0/mês. Líquido base / conservador / p25: n/d / n/d / n/d.

**Discord:** COMMUNITY: só 3 archive + 10 full nodes elegíveis no topo.

---
Dados: [`data/ranking_deep_2026-12-08_derived.json`](../data/ranking_deep_2026-12-08_derived.json). Fonte primária: chain (nó de arquivo) e repo oficial. Não é conselho financeiro.
