# SN67 Harnyx

**Estado (2026-12-08, análise profunda): RED FLAG** — ver [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md). Antes: Estado (2026-12-06/07): RED FLAG. Confirmado no refresh 2026-12-07 (nº 4 no [ranking de 2026-12-08](ranking-2026-12-08.md)).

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

## Análise profunda (2026-12-08)

Fonte: [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md).

**Veredicto:** A coorte de ~30 d ganhou bem (média de vida €12,5/dia), mas as de ~20 e ~10 d ganham ~€0 (mediana hoje €0) e 80% vai para o campeão. Tendência a piorar para quem entra agora; custos de LLM/pesquisa por cima.

#### Coortes (coldkeys novas)

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 32 | 0,84/0,72/0,59/0,56 | €14,68/€17,38/€13,31/€0,00 | €0,00 / €0,00 / €3,62 | €12,50 / €1,97 / €37,61 | 0,31 | 5 |
| ~20 d | 7 | 0,86/0,29/0,29/— | €4,03/€0,00/€0,00/— | €0,00 / €0,00 / €0,00 | €0,27 / €0,21 / €13,33 | 0,66 | 1 |
| ~10 d | 10 | 1,00/1,00/—/— | €0,00/€0,00/—/— | €0,00 / €0,00 / €0,00 | €0,23 / €0,00 / €0,50 | 0,70 | 4 |

#### Tendências (−30 / −20 / −10 / hoje)

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 840 | 922 | 982 | 875 |
| Registo (€) | 3,97 | 2,59 | 0,10 | 0,07 |
| Imunidade (dias) | 2,00 | 2,00 | 2,00 | 2,00 |
| top10 / top20 | 0,42 / 0,59 | 0,05 / 0,09 | 0,63 / 0,69 | 0,55 / 0,66 |
| ck1 / ck5 | 0,25 / 0,58 | 0,09 / 0,37 | 0,35 / 0,80 | 0,34 / 0,84 |
| Coldkeys / UIDs a ganhar | 29 / 101 | 34 / 224 | 23 / 110 | 24 / 142 |
| MinerBurned (−30/−20/−10/0 d) | 0,255 | 0,112 | 0,003 | 0,002 |

Registo em 30 d: mín 0,001 / mediana 0,004 / máx 0,036 TAO, coeficiente de variação 1,12. Rotação: 248 UIDs novos em 30 d, 0,88 de coldkeys já presentes (rotação de chaves).

**Código oficial (harnyx/harnyx):** `miner_task_emission.py`: **80% do orçamento para o(s) campeão(ões)** (`compose_champion_weights → {uid: 1.0}`), com retenção a decair 1,0/0,5/0,25 em decisões consecutivas; o resto por tiers (top 10% peso 2, top 50% peso 1) e multiplicadores de novidade. É preciso submeter um artefacto avaliado num benchmark (tarefas de pesquisa com LLM; BYOK de pesquisa). Winner-heavy.

**Atividade da equipa (30 d):** 149 commits, último 08/12; sem releases. Sem issues abertas sobre scoring.

**Custos e líquido:** CX33; + LLM/search BYOK UNKNOWN. Re-registo amortizado ≈ €0,1/mês. Líquido base / conservador / p25: +€90 / +€68 / −€6.

**Discord:** COMMUNITY: BYOK de pesquisa (Octen); provavelmente CPU.
