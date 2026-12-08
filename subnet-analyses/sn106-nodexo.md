# SN106 Nodexo

**Estado (2026-12-08): RED FLAG** — ver [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md).

**Veredicto:** GPU própria; newcomers €0; repo parado desde 07/2026.

## Coortes (coldkeys novas)

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 3 | 1,00/1,00/1,00/1,00 | €0,00/€0,00/€0,00/€0,00 | €0,00 / €0,00 / €0,00 | €0,00 / €0,00 / €0,00 | — | 3 |
| ~20 d | 1 | 1,00/1,00/1,00/— | €0,00/€0,00/€0,00/— | €0,00 / €0,00 / €0,00 | €0,00 / €0,00 / €0,00 | — | 1 |
| ~10 d | 1 | 1,00/1,00/—/— | €0,00/€0,00/—/— | €0,00 / €0,00 / €0,00 | €0,00 / €0,00 / €0,00 | — | 1 |

## Tendências (−30 / −20 / −10 / hoje)

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 106 | 409 | 289 | 274 |
| Registo (€) | 0,07 | 0,07 | 0,07 | 0,07 |
| Imunidade (dias) | 0,69 | 0,69 | 0,69 | 0,69 |
| top10 / top20 | 1,00 / 1,00 | 1,00 / 1,00 | 1,00 / 1,00 | 1,00 / 1,00 |
| ck1 / ck5 | 0,45 / 0,94 | 0,36 / 0,99 | 0,45 / 1,00 | 0,35 / 0,95 |
| Coldkeys / UIDs a ganhar | 6 / 6 | 6 / 6 | 5 / 5 | 7 / 7 |
| MinerBurned (−30/−20/−10/0 d) | 0,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 0,001 / mediana 0,001 / máx 0,001 TAO, coeficiente de variação 0,00. Rotação: 13 UIDs novos em 30 d, 0,23 de coldkeys já presentes (rotação de chaves).

**Código oficial (nodexo-ai/nodexo):** Marketplace de GPU. Score = preço de mercado da GPU × utilização × fiabilidade, gates duros, subsídio parado 20% (`scorer.py`). GPUs suportadas: H100, A100 80 GB, A6000, RTX 4090 (1). Precisa de host Docker com nvidia-smi. Repo parado desde 07/2026.

**Atividade da equipa (30 d):** 0 commits; último 23/07/2026 (repo parado ~4,5 meses). Sem issues abertas sobre scoring.

**Custos e líquido:** GPU própria (H100/A100/A6000/4090) com Docker. Re-registo amortizado ≈ €0,0/mês. Líquido base / conservador / p25: n/d / n/d / n/d.

**Discord:** Executores GPU (5090/B200).

---
Dados: [`data/ranking_deep_2026-12-08_derived.json`](../data/ranking_deep_2026-12-08_derived.json). Fonte primária: chain (nó de arquivo) e repo oficial. Não é conselho financeiro.
