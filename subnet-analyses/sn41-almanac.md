# SN41 Almanac

**Estado (2026-12-08): RED FLAG para iniciante (pay-to-play)** — ver [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md).

**Veredicto:** Não é mineração: é rebate de taxas de trading na Polymarket + bónus de PnL. Os €/dia da chain são em grande parte devolução das taxas pagas; exige capital em risco. Amostra n=8.

## Coortes (coldkeys novas)

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 1 | 1,00/1,00/1,00/— | €0,00/€60,01/€156,18/— | €315,71 / €315,71 / €315,71 | €122,62 / €122,62 / €122,62 | 7,21 | 0 |
| ~20 d | 5 | 1,00/1,00/1,00/— | €0,07/€0,31/€0,00/— | €0,40 / €0,00 / €254,37 | €3,41 / €0,11 / €150,19 | 1,87 | 0 |
| ~10 d | 2 | 1,00/1,00/—/— | €0,08/€9,52/—/— | €6,11 / €3,05 / €9,16 | €3,34 / €2,41 / €4,27 | 1,78 | 0 |

## Tendências (−30 / −20 / −10 / hoje)

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 4702 | 112 | 3698 | 2784 |
| Registo (€) | 14,11 | 14,11 | 14,11 | 14,11 |
| Imunidade (dias) | 2,00 | 2,00 | 2,00 | 2,00 |
| top10 / top20 | 0,21 / 0,41 | 0,53 / 0,64 | 0,38 / 0,64 | 0,70 / 0,92 |
| ck1 / ck5 | 0,02 / 0,11 | 0,25 / 0,57 | 0,05 / 0,22 | 0,11 / 0,44 |
| Coldkeys / UIDs a ganhar | 131 / 174 | 59 / 88 | 108 / 144 | 118 / 154 |
| MinerBurned (−30/−20/−10/0 d) | 0,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 0,100 / mediana 0,100 / máx 0,125 TAO, coeficiente de variação 0,03. Rotação: 28 UIDs novos em 30 d, 0,21 de coldkeys já presentes (rotação de chaves).

**Código oficial (corvxai/almanac):** Duas vias: Market (trading na Polymarket via almanac.market, taxa 1% em cada compra) e Forecasting (agentes; créditos pagos no portal). Market v2 (`src/validator/market/scoring.py`): **orçamento por época = taxas cobradas (1% do volume)**; score = quota_volume^0,65 × quota_PnL^0,35 com decaimento 0,93/época em 30 dias; cap 20% por trader; piso de devolução 0,57 das taxas num dia de perda; sobra vai para burn (UID 46). Em palavras simples: um **rebate de taxas + bónus por lucro**; precisa de capital em risco.

**Atividade da equipa (30 d):** 25 commits, último 07/12; sem releases. Sem issues abertas sobre scoring.

**Custos e líquido:** capital Polymarket + taxa 1% nas compras. Re-registo amortizado ≈ €0,0/mês. Líquido base / conservador / p25: n/d / n/d / n/d.

**Discord:** Trading em mercados de previsão.

---
Dados: [`data/ranking_deep_2026-12-08_derived.json`](../data/ranking_deep_2026-12-08_derived.json). Fonte primária: chain (nó de arquivo) e repo oficial. Não é conselho financeiro.
