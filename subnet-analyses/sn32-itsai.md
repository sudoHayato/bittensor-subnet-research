# SN32 ItsAI

**Estado (2026-12-08, análise profunda): RED FLAG** — ver [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md). Antes: Estado (2026-12-06/07): RED FLAG

## Links oficiais
- GitHub: https://github.com/It-s-AI/llm-detection
- Site: https://its-ai.org/en
- Taostats: https://taostats.io/subnets/32

## Métricas (snapshot 2026-12-06, TAO = €145,72)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,0303 TAO (€4,42) |
| Burn agora / -7d / -14d (TAO) | 0,0296 / 0,0457 / 0,0354 |
| Mineiros (UIDs sem validator permit) / a ganhar | 250 / 239 |
| Mediana bruta do mineiro a ganhar | €2,71/dia |
| Top 10 / top 20 UIDs (quota da emissão) | 5% / 10% |
| Coldkeys únicas / top 1 coldkey / top 5 coldkeys | 88 / 15% / 62% |
| Sobrevivência de UIDs novos ~10d / ~17d | 88% / 75% |
| Coldkeys novas (ausentes há 14d): nº / quota emissão | 3 / 20% |
| Hotkeys recentes de coldkeys conhecidas: nº / quota emissão | 156 / 58% |
| Coorte coldkeys novas @-7d: sobrevive / ganha / chega à mediana | 100% / 100% / 33% |

## Hardware / requisitos (fonte oficial)
- –

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Não. 3 coldkeys controlam os 44 UIDs "novos"; concentração de operadores.

Evidência registada na baseline: 3 coldkeys control the 44 "new" UIDs; operator concentration.

---
Dados: [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.

## Análise profunda (2026-12-08)

Fonte: [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md).

**Veredicto:** Deteção exige GPU 24 GB (~€228/mês) para ganhar ~€3,6–4/dia; Humanizer é rei-leva-85%.

#### Coortes (coldkeys novas)

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 20 | 1,00/0,90/0,80/0,62 | €4,49/€4,45/€4,29/€2,58 | €2,45 / €0,00 / €2,64 | €3,77 / €3,54 / €22,41 | 0,38 | 0 |
| ~20 d | 13 | 0,38/0,62/0,62/— | €0,00/€3,97/€3,28/— | €0,00 / €0,00 / €2,70 | €3,22 / €0,08 / €3,63 | 0,62 | 1 |
| ~10 d | 4 | 0,50/0,25/—/— | €0,00/€0,00/—/— | €0,00 / €0,00 / €7,32 | €0,04 / €0,00 / €8,56 | 0,28 | 2 |

#### Tendências (−30 / −20 / −10 / hoje)

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 1016 | 979 | 948 | 586 |
| Registo (€) | 7,12 | 5,86 | 6,08 | 5,00 |
| Imunidade (dias) | 1,00 | 1,00 | 1,00 | 1,00 |
| top10 / top20 | 0,05 / 0,09 | 0,05 / 0,09 | 0,05 / 0,10 | 0,05 / 0,09 |
| ck1 / ck5 | 0,38 / 0,68 | 0,18 / 0,61 | 0,27 / 0,65 | 0,25 / 0,67 |
| Coldkeys / UIDs a ganhar | 77 / 241 | 86 / 239 | 82 / 237 | 75 / 241 |
| MinerBurned (−30/−20/−10/0 d) | 0,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 0,020 / mediana 0,041 / máx 0,064 TAO, coeficiente de variação 0,22. Rotação: 247 UIDs novos em 30 d, 0,92 de coldkeys já presentes (rotação de chaves).

**Código oficial (It-s-AI/llm-detection):** Pesos = **65% deteção + 35% Humanizer** (mudou de 20% para 35% a 05/12). Humanizer: rei leva 85%, os dois reis anteriores 10%/5% (`crown.py`); o bundle corre numa H100 80 GB e cada avaliação é paga. Deteção: média de F1, FP-score e AP (`docs/incentive.md`) → paga quase igual entre miners competentes. `min_compute.yml` do miner de deteção: **GPU 24 GB obrigatória** (RTX 4090 recomendada), 24 GB RAM.

**Atividade da equipa (30 d):** 44 commits, último 05/12; sem releases. Sem issues abertas sobre scoring.

**Custos e líquido:** RTX 4090 RunPod $0.34/h (min_compute 24 GB). Re-registo amortizado ≈ €2,7/mês. Líquido base / conservador / p25: −€124 / −€111 / −€215.

**Discord:** TEAM/COMMUNITY: rei 85%; avaliação $100–150; bundle do rei público 12 h depois (confirmado no código).
