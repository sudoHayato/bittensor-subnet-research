# SN51 lium.io

**Estado (2026-12-08): RED FLAG (precisa de GPU própria)** — ver [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md).

**Veredicto:** Subsídio para GPUs paradas abaixo do preço de aluguer e com tetos por modelo; alugar para re-alugar dá prejuízo.

## Coortes (coldkeys novas)

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 2 | 1,00/1,00/1,00/— | €0,00/€302,06/€0,00/— | €0,00 / €0,00 / €0,00 | €5,21 / €2,60 / €7,81 | 7,05 | 1 |
| ~20 d | 4 | 1,00/1,00/1,00/— | €9,64/€6,69/€0,00/— | €11,92 / €5,59 / €18,25 | €11,65 / €1,76 / €21,09 | 2,59 | 0 |
| ~10 d | 1 | 1,00/1,00/—/— | €11,55/€17,62/—/— | €65,57 / €65,57 / €65,57 | €10,32 / €10,32 / €10,32 | 1,74 | 0 |

## Tendências (−30 / −20 / −10 / hoje)

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 11898 | 12095 | 16155 | 10106 |
| Registo (€) | 70,57 | 70,57 | 70,57 | 70,57 |
| Imunidade (dias) | 0,69 | 0,69 | 0,69 | 0,69 |
| top10 / top20 | 0,79 / 0,94 | 0,75 / 0,89 | 0,74 / 0,90 | 0,74 / 0,90 |
| ck1 / ck5 | 0,19 / 0,61 | 0,14 / 0,52 | 0,15 / 0,54 | 0,19 / 0,56 |
| Coldkeys / UIDs a ganhar | 60 / 60 | 62 / 62 | 75 / 76 | 68 / 69 |
| MinerBurned (−30/−20/−10/0 d) | 0,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 0,500 / mediana 0,500 / máx 0,573 TAO, coeficiente de variação 0,02. Rotação: 25 UIDs novos em 30 d, 0,04 de coldkeys já presentes (rotação de chaves).

**Código oficial (Datura-ai/lium-io):** Miners fornecem máquinas GPU para aluguer. GPU alugada ganha pelo preço de aluguer; GPU **parada** recebe subsídio ancorado no preço por modelo (comentário no código: uma 4090 parada recebe ~53% do preço alugado) e **com tetos por modelo na rede inteira** (4090/3090/A5000/A4000/L4: 10 máquinas single; H100/H200 cortados para 5 a 07/12). Precisa de host bare-metal/VM com Docker; alugar no RunPod/Vast para re-alugar aqui dá prejuízo por construção.

**Atividade da equipa (30 d):** 488 commits, último 08/12; 10 releases (v2.19.0 a 07/12). **Issues:** 12 abertas; #571 colateral (0,14 TAO) perdido após remove-executor (antiga, 2025).

**Custos e líquido:** GPU própria bare-metal (alugar para re-alugar = prejuízo). Re-registo amortizado ≈ €0,0/mês. Líquido base / conservador / p25: n/d / n/d / n/d.

**Discord:** Nada relevante.

---
Dados: [`data/ranking_deep_2026-12-08_derived.json`](../data/ranking_deep_2026-12-08_derived.json). Fonte primária: chain (nó de arquivo) e repo oficial. Não é conselho financeiro.
