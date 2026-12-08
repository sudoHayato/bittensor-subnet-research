# SN45 AlphaRidge

**Estado (2026-12-08): RED FLAG** — ver [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md).

**Veredicto:** Corrida pelo primeiro a reportar; newcomers ganham ~€0,09/dia; sobrevivência a 15 d 34%.

## Coortes (coldkeys novas)

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 41 | 0,85/0,49/0,29/0,38 | €1,25/€0,00/€0,00/€0,00 | €0,00 / €0,00 / €0,78 | €0,47 / €0,10 / €1,43 | 0,41 | 1 |
| ~20 d | 60 | 0,62/0,52/0,37/— | €0,00/€0,00/€0,00/— | €0,00 / €0,00 / €0,00 | €0,04 / €0,01 / €0,27 | 0,34 | 7 |
| ~10 d | 10 | 0,90/0,60/—/— | €0,04/€0,03/—/— | €0,00 / €0,00 / €2,12 | €0,04 / €0,01 / €2,06 | 0,83 | 3 |

## Tendências (−30 / −20 / −10 / hoje)

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 316 | 446 | 150 | 453 |
| Registo (€) | 1,42 | 0,07 | 0,07 | 0,07 |
| Imunidade (dias) | 1,00 | 1,00 | 1,00 | 1,00 |
| top10 / top20 | 0,06 / 0,12 | 0,32 / 0,47 | 0,69 / 0,82 | 0,43 / 0,57 |
| ck1 / ck5 | 0,33 / 0,85 | 0,35 / 0,71 | 0,37 / 0,82 | 0,17 / 0,49 |
| Coldkeys / UIDs a ganhar | 8 / 242 | 95 / 189 | 36 / 144 | 98 / 225 |
| MinerBurned (−30/−20/−10/0 d) | 0,652 | 0,499 | 0,809 | 0,358 |

Registo em 30 d: mín 0,001 / mediana 0,001 / máx 0,030 TAO, coeficiente de variação 1,87. Rotação: 227 UIDs novos em 30 d, 0,53 de coldkeys já presentes (rotação de chaves).

**Código oficial (Team-Rizzo/alpharidge-ai):** Miners encontram eventos novos na web e submetem claims com URL. **O primeiro a reportar ganha o evento** (winner-take-all por evento). pontos = preço do tier (3/12) × confiança da fonte × idade; scoops 5× se confirmados, 2× de dívida se não. Quota = pontos / max(total, capacidade); abaixo da capacidade o resto queima (UID 189). Multiplicador de qualidade por coldkey começa em 0,8×. Só CPU.

**Atividade da equipa (30 d):** 30 commits, último 01/12 (versões 4.2.1→4.3.3 no histórico). Sem issues abertas sobre scoring.

**Custos e líquido:** CX33 (CPU). Re-registo amortizado ≈ €0,1/mês. Líquido base / conservador / p25: −€6 / −€9 / −€9.

**Discord:** —

---
Dados: [`data/ranking_deep_2026-12-08_derived.json`](../data/ranking_deep_2026-12-08_derived.json). Fonte primária: chain (nó de arquivo) e repo oficial. Não é conselho financeiro.
