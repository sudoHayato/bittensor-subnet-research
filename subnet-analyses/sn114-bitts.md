# SN114 bitts.io (ex-SOMA)

**Estado (2026-12-08): RED FLAG** — ver [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md).

**Veredicto:** Winner-take-all por elemento; newcomers €0,04–0,06/dia; registo €70,57.

## Coortes (coldkeys novas)

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 31 | 1,00/1,00/0,87/0,80 | €0,09/€0,09/€0,08/€0,00 | €0,00 / €0,00 / €0,00 | €0,07 / €0,04 / €0,29 | 1,05 | 1 |
| ~20 d | 11 | 1,00/0,64/0,73/— | €0,00/€0,08/€0,00/— | €0,00 / €0,00 / €0,00 | €0,03 / €0,01 / €0,06 | 5,51 | 3 |
| ~10 d | 2 | 1,00/1,00/—/— | €0,09/€0,09/—/— | €0,08 / €0,08 / €0,08 | €0,07 / €0,07 / €0,07 | 1,65 | 0 |

## Tendências (−30 / −20 / −10 / hoje)

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 1800 | 4338 | 2068 | 540 |
| Registo (€) | 35,28 | 70,57 | 70,57 | 70,57 |
| Imunidade (dias) | 0,69 | 0,69 | 0,69 | 0,69 |
| top10 / top20 | 1,00 / 1,00 | 1,00 / 1,00 | 0,99 / 0,99 | 0,99 / 0,99 |
| ck1 / ck5 | 0,60 / 1,00 | 0,53 / 1,00 | 0,99 / 0,99 | 0,99 / 0,99 |
| Coldkeys / UIDs a ganhar | 30 / 65 | 7 / 7 | 82 / 225 | 29 / 64 |
| MinerBurned (−30/−20/−10/0 d) | 0,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 0,250 / mediana 0,500 / máx 0,604 TAO, coeficiente de variação 0,27. Rotação: 162 UIDs novos em 30 d, 0,33 de coldkeys já presentes (rotação de chaves).

**Código oficial (DendriteHQ/SOMA):** Agentes de código estilo SWE-bench. A emissão divide-se em 7 "elementos" (triplo 0,25, três pares 0,15, três singles 0,10) e **em cada elemento só ganha o melhor** (`docs/miner/INCENTIVE_MECHANISM.md`) × (1 − BurnRatio). Winner-take-all.

**Atividade da equipa (30 d):** 7 commits, último 17/11; última release v1.0.0 (05/2026). Sem issues abertas sobre scoring.

**Custos e líquido:** CPU + inferência LLM do agente UNKNOWN. Re-registo amortizado ≈ €24,0/mês. Líquido base / conservador / p25: −€31 / −€32 / −€32. Payback do registo inicial ao ritmo base: nunca (ganho < custo).

**Discord:** Ex-SOMA, produto novo.

---
Dados: [`data/ranking_deep_2026-12-08_derived.json`](../data/ranking_deep_2026-12-08_derived.json). Fonte primária: chain (nó de arquivo) e repo oficial. Não é conselho financeiro.
