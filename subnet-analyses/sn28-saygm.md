# SN28 SayGM

**Estado (2026-12-08, análise profunda): RED FLAG para iniciante (custo real desconhecido)** — ver [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md). Antes: Estado (2026-12-06/07): AMARELO: custo não verificado

## Links oficiais
- GitHub: https://github.com/taostat/gm-miner
- Site: https://saygm.com/
- Taostats: https://taostats.io/subnets/28

## Métricas (snapshot 2026-12-06, TAO = €145,72)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,1973 TAO (€28,75) |
| Burn agora / -7d / -14d (TAO) | 0,1973 / 0,1973 / 0,1973 |
| Mineiros (UIDs sem validator permit) / a ganhar | 244 / 121 |
| Mediana bruta do mineiro a ganhar | €31,41/dia |
| Top 10 / top 20 UIDs (quota da emissão) | 37% / 54% |
| Coldkeys únicas / top 1 coldkey / top 5 coldkeys | 195 / 7% / 24% |
| Sobrevivência de UIDs novos ~10d / ~17d | 100% / 100% |
| Coldkeys novas (ausentes há 14d): nº / quota emissão | 43 / 25% |
| Hotkeys recentes de coldkeys conhecidas: nº / quota emissão | 11 / 12% |
| Coorte coldkeys novas @-7d: sobrevive / ganha / chega à mediana | 100% / 55% / 36% |

## Hardware / requisitos (fonte oficial)
- miners supply own upstream provider API keys (Anthropic/OpenAI/...) + Phala Cloud TDX deployment (tdx.medium 2vCPU/4GiB)  
  Fonte: `taostat/gm-miner README`
- Custos recorrentes / notas: Chaves de API de providers upstream próprias + Phala Cloud TDX (tdx.medium 2 vCPU / 4 GiB).

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Na chain, as coldkeys novas sobrevivem 100%, mas só ~55% ganham e ~36% chegam à mediana. O mineiro paga a capacidade de API dos providers (Anthropic/OpenAI/...) e o deploy em Phala; a margem não é verificável.

Evidência registada na baseline: Fresh coldkeys survive 100% and earn ~EUR6/day, but miners fund upstream provider API capacity (Anthropic/OpenAI/...) + Phala deploy; margin unverifiable.

---
Dados: [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.

## Análise profunda (2026-12-08)

Fonte: [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md).

**Veredicto:** Os €26/dia brutos são, pelo código, ≤ ao valor em USD servido aos compradores, que o miner pagou ao fornecedor. O lucro é só a margem de sourcing; com pool sobre-subscrito paga-se < $1 por $1. Precisa de capital para tokens + Phala. Não é exclusão por hardware.

#### Coortes (coldkeys novas)

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 22 | 1,00/1,00/1,00/1,00 | €1,11/€3,95/€0,00/€0,00 | €1,52 / €0,00 / €30,01 | €14,44 / €5,02 / €22,59 | 0,34 | 0 |
| ~20 d | 15 | 1,00/1,00/1,00/— | €24,55/€0,00/€0,00/— | €0,00 / €0,00 / €52,61 | €30,26 / €23,50 / €95,70 | 0,63 | 1 |
| ~10 d | 14 | 1,00/1,00/—/— | €27,53/€32,33/—/— | €32,67 / €0,97 / €53,78 | €76,67 / €58,89 / €101,57 | 0,33 | 0 |

#### Tendências (−30 / −20 / −10 / hoje)

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 8291 | 8403 | 7559 | 6133 |
| Registo (€) | 27,85 | 27,85 | 27,85 | 27,85 |
| Imunidade (dias) | 0,50 | 0,50 | 0,50 | 0,50 |
| top10 / top20 | 0,61 / 0,78 | 0,60 / 0,76 | 0,42 / 0,59 | 0,40 / 0,55 |
| ck1 / ck5 | 0,44 / 0,64 | 0,24 / 0,52 | 0,19 / 0,39 | 0,11 / 0,31 |
| Coldkeys / UIDs a ganhar | 77 / 88 | 109 / 127 | 87 / 108 | 104 / 124 |
| MinerBurned (−30/−20/−10/0 d) | 0,001 | 0,001 | 0,001 | 0,001 |

Registo em 30 d: mín 0,197 / mediana 0,197 / máx 0,234 TAO, coeficiente de variação 0,04. Rotação: 134 UIDs novos em 30 d, 0,12 de coldkeys já presentes (rotação de chaves).

**Código oficial (taostat/gm-miner, taostat/gm-validator):** **Revenda de API de LLM.** O miner traz chaves pagas (Anthropic/OpenAI/…) e uma conta Phala (CVM Intel TDX alugada, `tdx.small`/`tdx.medium`). Declara um desconto sobre o retalho. Validador (`taostat/gm-validator`, `alpha_economics.py`): `peso_i = consumed_usd_i / pool_usd`, com `pool_usd = emissão × 0,41 × preço do alpha`; se a procura é menor que o pool o resto vai para burn (UID do dono); se é maior, renormaliza para baixo. Ou seja: **recebes em alpha, no máximo, o valor em dólares que serviste**, e pagaste o upstream do teu bolso. O lucro é a margem entre o que pagas ao fornecedor e o que te é pago (MinerBurned ~0 → pool sobre-subscrito → paga < $1 por $1 servido). Correção ao ranking anterior: o TDX é **alugado** (Phala ~€41/mês), não exige hardware próprio — o problema é económico, não de hardware.

**Atividade da equipa (30 d):** gm-miner 31 commits, último 08/12; 10 releases (v0.6.6-dev a 08/12); gm-validator ativo (push 02/12). Sem issues abertas sobre scoring.

**Custos e líquido:** Phala tdx.small ~€41 + gasto em API upstream (≈ receita bruta). Re-registo amortizado ≈ €0,0/mês. Líquido base / conservador / p25: n/d / n/d / n/d.

**Discord:** Dono = Taostats (mogmachine). Sem info de mineração no Discord.
