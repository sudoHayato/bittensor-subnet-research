# SN117 everyframe.studio

**Estado (2026-12-08): RED FLAG (custos desconhecidos + ToS)** — ver [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md).

**Veredicto:** Revenda de APIs de geração com autorização dos fornecedores; mediana dos newcomers €0 (n=7).

## Coortes (coldkeys novas)

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 4 | 1,00/1,00/1,00/1,00 | €0,00/€0,00/€0,00/€35,41 | €0,00 / €0,00 / €143,68 | €1,44 / €0,00 / €40,48 | 12,00 | 2 |
| ~20 d | 0 | — | — | — | — | — | — |
| ~10 d | 3 | 1,00/1,00/—/— | €0,00/€0,00/—/— | €0,00 / €0,00 / €30,79 | €0,39 / €0,20 / €4,56 | 4,15 | 1 |

## Tendências (−30 / −20 / −10 / hoje)

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 565 | 183 | 111 | 1459 |
| Registo (€) | 7,06 | 7,06 | 7,06 | 7,06 |
| Imunidade (dias) | 3,00 | 3,00 | 3,00 | 3,00 |
| top10 / top20 | 0,76 / 0,99 | 0,77 / 1,00 | 0,91 / 1,00 | 1,00 / 1,00 |
| ck1 / ck5 | 0,25 / 0,83 | 0,22 / 0,73 | 0,32 / 0,88 | 0,39 / 0,99 |
| Coldkeys / UIDs a ganhar | 11 / 26 | 12 / 25 | 10 / 21 | 8 / 17 |
| MinerBurned (−30/−20/−10/0 d) | 0,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 0,050 / mediana 0,050 / máx 0,069 TAO, coeficiente de variação 0,05. Rotação: 23 UIDs novos em 30 d, 0,26 de coldkeys já presentes (rotação de chaves).

**Código oficial (everyframe-studio/everyframe-miner):** Worker atestado na cloud (Phala) que recebe jobs de imagem/vídeo e chama as APIs do miner (Google, Kling, Seedance, …). O miner paga as APIs e dá desconto sobre a recompensa base; custo de hosting só aparece no deploy (desconhecido). Os termos exigem **autorização de revenda dos fornecedores** ("uma chave de API não é aprovação"). Scoring do validador não está no repo.

**Atividade da equipa (30 d):** 183 commits, último 08/12; 10 releases (v1.3.7 a 08/12). Sem issues abertas sobre scoring.

**Custos e líquido:** VM atestada (Phala) + APIs de geração; custo UNKNOWN. Re-registo amortizado ≈ €0,0/mês. Líquido base / conservador / p25: n/d / n/d / n/d.

**Discord:** Só promoção.

---
Dados: [`data/ranking_deep_2026-12-08_derived.json`](../data/ranking_deep_2026-12-08_derived.json). Fonte primária: chain (nó de arquivo) e repo oficial. Não é conselho financeiro.
