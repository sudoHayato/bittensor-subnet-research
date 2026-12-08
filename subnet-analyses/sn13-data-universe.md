# SN13 Data Universe

**Estado (2026-12-08, análise profunda): MARGINAL / RED FLAG de moat** — ver [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md). Antes: Estado (2026-12-06/07): RED FLAG para quem começa do zero

## Links oficiais
- GitHub: https://github.com/macrocosm-os/data-universe
- Site: https://datauniverse.macrocosmos.ai/
- Taostats: https://taostats.io/subnets/13

## Métricas (snapshot 2026-12-06, TAO = €145,72)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,0143 TAO (€2,08) |
| Burn agora / -7d / -14d (TAO) | 0,0139 / 0,0086 / 0,0084 |
| Mineiros (UIDs sem validator permit) / a ganhar | 247 / 232 |
| Mediana bruta do mineiro a ganhar | €1,76/dia |
| Top 10 / top 20 UIDs (quota da emissão) | 6% / 11% |
| Coldkeys únicas / top 1 coldkey / top 5 coldkeys | 146 / 3% / 13% |
| Sobrevivência de UIDs novos ~10d / ~17d | 73% / 68% |
| Coldkeys novas (ausentes há 14d): nº / quota emissão | 43 / 21% |
| Hotkeys recentes de coldkeys conhecidas: nº / quota emissão | 180 / 70% |
| Coorte coldkeys novas @-7d: sobrevive / ganha / chega à mediana | 65% / 65% / 35% |

## Hardware / requisitos (fonte oficial)
- "low-tier machine", needs bandwidth+disk; python>=3.10; Apify token or own scrapers; Reddit unauth JSON endpoints 403 as of 2026  
  Fonte: `macrocosm-os/data-universe docs/miner.md`
- Custos recorrentes / notas: Máquina fraca sem GPU, mas precisa de bandwidth e disco; token Apify ou scrapers próprios (custo recorrente). Reddit sem autenticação dá 403.

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Não de forma sustentável. A chain mostra muitos UIDs novos a ganhar alguma coisa, mas pouco: o pool dos mineiros é ~2,9 TAO/dia para ~239 mineiros (mediana ~€1,9/dia brutos). O código de pontuação favorece volume e histórico: a credibilidade começa em 0 e entra com expoente 2,5, o reward S3 cresce com o volume (linhas × 300 B × coverage²), há janela de frescura de 30 dias e resets de score repetidos. ~70% da emissão vai para hotkeys recentes de coldkeys já conhecidas (operadores com infraestrutura existente; inferido). Os custos de scraping (ex.: scraper do X na Apify a ~$0,40/1000 tweets) podem superar os ganhos.

Evidência registada na baseline: Pool only 2.9 TAO/day over 239 miners (median ~EUR1.9/day gross) vs Apify X scraping $0.40/1k tweets => break-even ~150k tweets/month. Code: credibility starts 0 (^2.5), volume/effective-size based S3 boost, 30-day freshness window, repeated score resets. 70% of emission goes to fresh hotkeys of already-known coldkeys (operators with existing infra).

## Discord
Ver [discord-notes/notes.md](../discord-notes/notes.md), #13 dataverse: exploit de inflação de tamanho de registos P2P/Reddit corrigido pela equipa (PR #947, 07/12); reward de S3 (volume) vai subir; pins com resets de score.

---
Dados: [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.

## Análise profunda (2026-12-08)

Fonte: [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md).

**Veredicto:** Paga quase plana (top10 = 4,9%) e estável: newcomers ~€1,6–2,2/dia com 87% de sobrevivência a 15 d. Líquido +€27…+€58 só **antes** de APIs de scraping (desconhecidas) e já causou prejuízo ao utilizador; credibilidade^2,5 e resets frequentes.

#### Coortes (coldkeys novas)

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 85 | 1,00/1,00/0,87/0,94 | €2,05/€2,18/€2,32/€1,95 | €2,06 / €2,03 / €2,06 | €1,73 / €1,47 / €2,13 | 0,40 | 0 |
| ~20 d | 2 | 0,00/1,00/1,00/— | €0,00/€1,87/€0,77/— | €1,03 / €0,51 / €1,54 | €0,76 / €0,68 / €0,84 | 0,33 | 0 |
| ~10 d | 18 | 0,56/0,17/—/— | €0,44/€0,00/—/— | €0,00 / €0,00 / €0,00 | €0,84 / €0,54 / €1,17 | 0,25 | 2 |

#### Tendências (−30 / −20 / −10 / hoje)

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 479 | 462 | 437 | 420 |
| Registo (€) | 4,26 | 4,42 | 1,81 | 0,22 |
| Imunidade (dias) | 1,67 | 1,67 | 1,67 | 1,67 |
| top10 / top20 | 0,05 / 0,10 | 0,05 / 0,10 | 0,05 / 0,10 | 0,05 / 0,10 |
| ck1 / ck5 | 0,04 / 0,19 | 0,04 / 0,18 | 0,04 / 0,18 | 0,04 / 0,15 |
| Coldkeys / UIDs a ganhar | 101 / 241 | 105 / 238 | 118 / 236 | 146 / 234 |
| MinerBurned (−30/−20/−10/0 d) | 0,704 | 0,710 | 0,709 | 0,712 |

Registo em 30 d: mín 0,001 / mediana 0,013 / máx 0,048 TAO, coeficiente de variação 0,62. Rotação: 244 UIDs novos em 30 d, 0,89 de coldkeys já presentes (rotação de chaves).

**Código oficial (macrocosm-os/data-universe):** Scraping (X/Reddit/YouTube) para S3 e P2P. Miner novo começa com **credibilidade 0** (S3 0,1) e o score é multiplicado por credibilidade^2,5 (`rewards/miner_scorer.py`); há EMA de credibilidade on-demand. O log de versões mostra **resets repetidos** (v3…v19; v19 a 07/12 depois de corpos Reddit inflacionados ~400×; antes um cluster sybil de 164 hotkeys). Burn de emissão do dono ~70% (MinerBurned 0,71 estável). Paga por volume e cobertura: vantagem de quem tem mais dados.

**Atividade da equipa (30 d):** 27 commits, último 07/12; 2 releases em 30 d (v1.18.77 a 07/12). **Issues:** 8 abertas; de scoring: #880 (byte_difference_allowed=0 faz falhar posts Reddit válidos, 16/07) e #821 (cap de p2p/s3 pelos scores OD = ponto único de falha, 10/04).

**Custos e líquido:** CX33; + scraping APIs/storage UNKNOWN. Re-registo amortizado ≈ €0,1/mês. Líquido base / conservador / p25: +€39 / +€58 / +€27.

**Discord:** TEAM/pins: resets de score, burn 90%→70%, reward S3 = linhas × 300 B × coverage², credibilidade^2,5 (confirmado no código).
