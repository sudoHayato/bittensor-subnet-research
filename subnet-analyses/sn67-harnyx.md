# SN67 Harnyx

**Estado (2026-12-06/07): RED FLAG. Confirmado no refresh 2026-12-07 (nº 4 no [ranking de 2026-12-08](ranking-2026-12-08.md)).**

## Links oficiais
- GitHub: https://github.com/harnyx/harnyx
- Site: https://harnyx.ai/
- Taostats: https://taostats.io/subnets/67

## Métricas (snapshot 2026-12-06, TAO = €145,72)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,0005 TAO (€0,07) |
| Burn agora / -7d / -14d (TAO) | 0,0005 / 0,0005 / 0,0156 |
| Mineiros (UIDs sem validator permit) / a ganhar | 247 / 110 |
| Mediana bruta do mineiro a ganhar | €4,35/dia |
| Top 10 / top 20 UIDs (quota da emissão) | 42% / 53% |
| Coldkeys únicas / top 1 coldkey / top 5 coldkeys | 42 / 30% / 67% |
| Sobrevivência de UIDs novos ~10d / ~17d | 68% / 41% |
| Coldkeys novas (ausentes há 14d): nº / quota emissão | 21 / 12% |
| Hotkeys recentes de coldkeys conhecidas: nº / quota emissão | 208 / 87% |
| Coorte coldkeys novas @-7d: sobrevive / ganha / chega à mediana | 29% / 0% / 0% |

## Refresh 2026-12-07 (chain ~23:20–23:45 Lisboa, TAO = €141,69; vetor de incentivo)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,0005 TAO (€0,07) |
| Miners / com incentivo >0 | 248 / 207 |
| Burn da emissão dos miners | 0,5% |
| Incentivo pago a miners não-dono | €875,2/dia |
| Pagamento por UID | todos os miners que ganham recebem **exatamente €4,23/dia** (partilha igual) |
| Maior coldkey: UIDs / share | **90 / 38,6%**; só 35 coldkeys para 248 miners |
| Rotação (hotkeys novas de coldkeys conhecidas) | **92,8%** do incentivo |
| Coldkeys novas: n / % a ganhar / mediana | 15 / 60% / €4,23 snapshot, **€1,54/dia média 14 d**; 5–7% do incentivo |
| Sobrevivência coldkey nova, coorte a −8,1 d | **7% (1/14)** (43,5% a −4,1 d) |

Repo oficial (commits a 07/12): "**Failed batches divide the entire emission equally among distinct participant hotkeys**", incentivo direto a ter muitas hotkeys. BYOK: chaves próprias de LLM/pesquisa (OpenRouter, Octen, Exa, Tavily, Firecrawl…). Um novo com uma key ganha ~€1,5–4/dia, e as coldkeys novas são desregistadas em massa. **RED FLAG.**

## Hardware / requisitos (fonte oficial)
- LLM.

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Não. Coldkeys novas: 37% a ganhar, mediana ~0; custo de LLM; concentração de operadores.

Evidência registada na baseline: Fresh coldkeys 37% earning, median ~0; LLM cost; operator concentration.

---
Dados: [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.
