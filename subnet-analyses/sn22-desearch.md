# SN22 Desearch

**Estado (2026-12-08, análise profunda): RED FLAG** — ver [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md). Antes: Estado (2026-12-06/07): RED FLAG

## Links oficiais
- GitHub: https://github.com/datura-ai/desearch
- Site: https://desearch.ai
- Taostats: https://taostats.io/subnets/22

## Métricas (snapshot 2026-12-06, TAO = €145,72)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,0005 TAO (€0,07) |
| Burn agora / -7d / -14d (TAO) | 0,0005 / 0,0218 / 0,0267 |
| Mineiros (UIDs sem validator permit) / a ganhar | 247 / 245 |
| Mediana bruta do mineiro a ganhar | €3,11/dia |
| Top 10 / top 20 UIDs (quota da emissão) | 7% / 12% |
| Coldkeys únicas / top 1 coldkey / top 5 coldkeys | 13 / 18% / 69% |
| Sobrevivência de UIDs novos ~10d / ~17d | 73% / 37% |
| Coldkeys novas (ausentes há 14d): nº / quota emissão | 6 / 23% |
| Hotkeys recentes de coldkeys conhecidas: nº / quota emissão | 186 / 76% |
| Coorte coldkeys novas @-7d: sobrevive / ganha / chega à mediana | 100% / 100% / 100% |

## Hardware / requisitos (fonte oficial)
- APIs de scraping/LLM (ver docs do projeto).

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Não. 13 coldkeys detêm quase todos os UIDs (top 10 coldkeys 96%); hotkeys recentes de coldkeys conhecidas = 76% da emissão; usa GPU para embeddings.

Evidência registada na baseline: 13 coldkeys hold ~all UIDs (top10 coldkeys 96%); GPU embedding; fresh hotkeys of known coldkeys 76% emission.

---
Dados: [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.

## Análise profunda (2026-12-08)

Fonte: [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md).

**Veredicto:** Sobrevivência a 15 d 15%; média de vida €0,90/dia; proxies/ScrapingDog pagos.

#### Coortes (coldkeys novas)

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 80 | 0,71/0,61/0,25/0,46 | €0,28/€0,90/€0,00/€0,00 | €0,00 / €0,00 / €0,00 | €0,85 / €0,51 / €1,31 | 0,32 | 0 |
| ~20 d | 61 | 0,84/0,43/0,02/— | €3,49/€0,00/€0,00/— | €0,00 / €0,00 / €0,00 | €0,95 / €0,56 / €1,31 | 0,35 | 0 |
| ~10 d | 3 | 0,67/0,67/—/— | €35,51/€32,03/—/— | €33,15 / €16,57 / €35,67 | €30,82 / €15,41 / €31,18 | 0,37 | 1 |

#### Tendências (−30 / −20 / −10 / hoje)

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 801 | 772 | 769 | 745 |
| Registo (€) | 1,35 | 3,52 | 0,91 | 0,13 |
| Imunidade (dias) | 1,00 | 1,00 | 1,00 | 1,00 |
| top10 / top20 | 0,06 / 0,11 | 0,06 / 0,12 | 0,05 / 0,10 | 0,05 / 0,10 |
| ck1 / ck5 | 0,18 / 0,71 | 0,07 / 0,23 | 0,18 / 0,63 | 0,18 / 0,70 |
| Coldkeys / UIDs a ganhar | 21 / 242 | 144 / 245 | 25 / 242 | 13 / 239 |
| MinerBurned (−30/−20/−10/0 d) | 0,303 | 0,300 | 0,302 | 0,301 |

Registo em 30 d: mín 0,001 / mediana 0,025 / máx 0,154 TAO, coeficiente de variação 0,91. Rotação: 247 UIDs novos em 30 d, 0,79 de coldkeys já presentes (rotação de chaves).

**Código oficial (Desearch-ai/subnet-22 (ex datura-ai/desearch)):** Duas pools (crawling e embeddings). Quota = linhas (ou caracteres) verificadas / total de todos nas últimas **24 h** (`docs/emission.md`, `neurons/validators/weights.py`); pool sem trabalho vai para burn (`EMISSION_CONTROL_HOTKEY`). Hotkey nova: todos os uploads verificados até 10 aprovações; orçamento começa em 1 tarefa e cresce ×1,5 por tarefa paga até 100; 2 falhas em 10 = devolve 24 h e bloqueio de 48 h. Compete-se em **throughput** (proxies, ScrapingDog). MinerBurned ~0,30.

**Atividade da equipa (30 d):** 138 commits, último 25/11; sem releases recentes. **Issues:** 1 aberta: #416 (04/12) "reprodução dos pesos por volume pago falha um teste adversarial".

**Custos e líquido:** CX33; + proxies/ScrapingDog UNKNOWN. Re-registo amortizado ≈ €0,2/mês. Líquido base / conservador / p25: +€18 / −€9 / +€7.

**Discord:** COMMUNITY: problemas de validadores, cortes de paga, menção a whitelist (não confirmada no código).
