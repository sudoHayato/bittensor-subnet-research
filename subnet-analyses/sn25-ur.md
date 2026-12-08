# SN25 UR

**Estado (2026-12-08): RED FLAG** — ver [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md).

**Veredicto:** Só 10% da alocação de miners vai para fornecedores no lançamento; newcomers ~€1/dia hoje; custo de IPs/banda desconhecido; COMMUNITY diz que os 2 maiores são do dono.

## Coortes (coldkeys novas)

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 1 | 1,00/1,00/1,00/1,00 | €0,00/€0,00/€0,00/€0,00 | €0,00 / €0,00 / €0,00 | €0,00 / €0,00 / €0,00 | — | 1 |
| ~20 d | 10 | 1,00/1,00/1,00/— | €0,00/€21,20/€3,61/— | €1,12 / €0,36 / €1,18 | €8,96 / €2,25 / €9,37 | 3,90 | 2 |
| ~10 d | 2 | 1,00/1,00/—/— | €0,00/€1,98/—/— | €1,51 / €0,75 / €2,26 | €1,46 / €0,73 / €2,19 | 4,41 | 1 |

## Tendências (−30 / −20 / −10 / hoje)

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 172 | 115 | 154 | 146 |
| Registo (€) | 0,07 | 0,07 | 0,07 | 0,07 |
| Imunidade (dias) | 3,00 | 3,00 | 3,00 | 3,00 |
| top10 / top20 | 1,00 / 1,00 | 1,00 / 1,00 | 1,00 / 1,00 | 0,92 / 1,00 |
| ck1 / ck5 | 0,70 / 1,00 | 1,00 / 1,00 | 0,49 / 0,83 | 0,70 / 0,87 |
| Coldkeys / UIDs a ganhar | 2 / 2 | 1 / 1 | 8 / 8 | 20 / 21 |
| MinerBurned (−30/−20/−10/0 d) | 0,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 0,001 / mediana 0,001 / máx 0,001 TAO, coeficiente de variação 0,00. Rotação: 29 UIDs novos em 30 d, 0,10 de coldkeys já presentes (rotação de chaves).

**Código oficial (urfoundation/sn):** VPN descentralizada: fornecedores juntam-se a Node Operators; cauda de pools (1−θ) e cabeça de até 200 "fleets" (θ=0,3). No lançamento da mainnet só **10% da alocação de miners** ("momentum") vai para fornecedores; o resto para a reserva `ur-reserve`. NOs depositam α numa reserva imutável. Um UID isolado tem pouco a ganhar.

**Atividade da equipa (30 d):** 504 commits, último 07/12; 2 releases. Sem issues abertas sobre scoring.

**Custos e líquido:** IPs/largura de banda; custo UNKNOWN. Re-registo amortizado ≈ €0,0/mês. Líquido base / conservador / p25: n/d / n/d / n/d.

**Discord:** COMMUNITY: os 2 maiores miners são do dono (por verificar).

---
Dados: [`data/ranking_deep_2026-12-08_derived.json`](../data/ranking_deep_2026-12-08_derived.json). Fonte primária: chain (nó de arquivo) e repo oficial. Não é conselho financeiro.
