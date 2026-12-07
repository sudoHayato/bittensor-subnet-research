# SN13 Data Universe

**Estado (2026-12-06/07): RED FLAG para quem começa do zero**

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
