# SN31 rec4ll (Recall)

**Estado (2026-12-08): RED FLAG** — ver [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md).

**Veredicto:** Pagamento igual por fallback; sobrevivência a 15 d 25%; registo €139,73 (min_burn 0,99) → re-registo come tudo (−€101 base).

## Coortes (coldkeys novas)

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 7 | 1,00/1,00/0,43/0,00 | €0,00/€0,00/€0,00/€0,00 | €0,00 / €0,00 / €0,00 | €2,00 / €1,85 / €2,11 | 9,18 | 0 |
| ~20 d | 246 | 0,84/0,60/0,24/— | €8,25/€8,24/€0,00/— | €0,00 / €0,00 / €0,00 | €3,53 / €2,28 / €5,40 | 0,45 | 0 |
| ~10 d | 165 | 0,92/0,85/—/— | €7,89/€6,92/—/— | €6,85 / €6,85 / €6,85 | €7,00 / €6,55 / €7,19 | 0,42 | 0 |

## Tendências (−30 / −20 / −10 / hoje)

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 1334 | 1559 | 1841 | 1712 |
| Registo (€) | 334,63 | 58,60 | 55,13 | 139,73 |
| Imunidade (dias) | 0,69 | 0,69 | 0,69 | 0,69 |
| top10 / top20 | 1,00 / 1,00 | 0,09 / 0,18 | 0,04 / 0,09 | 0,04 / 0,08 |
| ck1 / ck5 | 0,17 / 0,83 | 0,01 / 0,05 | 0,00 / 0,02 | 0,00 / 0,02 |
| Coldkeys / UIDs a ganhar | 6 / 6 | 118 / 118 | 241 / 241 | 250 / 250 |
| MinerBurned (−30/−20/−10/0 d) | 0,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 0,250 / mediana 0,415 / máx 2,371 TAO, coeficiente de variação 0,75. Rotação: 250 UIDs novos em 30 d, 0,30 de coldkeys já presentes (rotação de chaves).

**Código oficial (rec4ll-main/recall-validator, rec4ll-main/recall-miner):** `recall-validator` (`docs/MASTER.md`, `allocation_v3.py`): unidades por trabalho; **"se nenhum miner ganha unidades, as 100 unidades dividem-se igualmente por todos"** → o pagamento quase igual atual é este fallback. Só uma hotkey por coldkey ganha. TEAM: min_burn subiu 0,25→0,99 TAO (temporário); TDX planeado.

**Atividade da equipa (30 d):** validator 4 + miner 10 commits; releases 22/11 e 02/12. Sem issues abertas sobre scoring.

**Custos e líquido:** CX53 16c/32GB (min_compute 8c/32GB/200GB). Re-registo amortizado ≈ €209,6/mês. Líquido base / conservador / p25: −€101 / −€240 / −€152. Payback do registo inicial ao ritmo base: ~39 dias.

**Discord:** TEAM 03/12: min_burn 0,25→0,99 TAO temporário; TDX planeado.

---
Dados: [`data/ranking_deep_2026-12-08_derived.json`](../data/ranking_deep_2026-12-08_derived.json). Fonte primária: chain (nó de arquivo) e repo oficial. Não é conselho financeiro.
