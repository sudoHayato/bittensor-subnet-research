# SN79 MVTRX

**Estado (2026-12-06/07): CONDICIONAL (teste barato, só com estratégia de trading com edge). Refresh 2026-12-07: mantém-se CONDICIONAL, nº 1 no [ranking de 2026-12-08](ranking-2026-12-08.md).**

## Links oficiais
- GitHub: https://github.com/taos-im/sn-79
- Site: https://mvtrx.ai
- X: https://x.com/mvtrx_79
- Taostats: https://taostats.io/subnets/79

## Métricas (snapshot 2026-12-06, TAO = €145,72)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,0778 TAO (€11,34) |
| Burn agora / -7d / -14d (TAO) | 0,0759 / 0,0587 / 0,1144 |
| Mineiros (UIDs sem validator permit) / a ganhar | 255 / 253 |
| Mediana bruta do mineiro a ganhar | €4,56/dia |
| Top 10 / top 20 UIDs (quota da emissão) | 8% / 15% |
| Coldkeys únicas / top 1 coldkey / top 5 coldkeys | 53 / 17% / 41% |
| Sobrevivência de UIDs novos ~10d / ~17d | 40% / 19% |
| Coldkeys novas (ausentes há 14d): nº / quota emissão | 29 / 36% |
| Hotkeys recentes de coldkeys conhecidas: nº / quota emissão | 147 / 57% |
| Coorte coldkeys novas @-7d: sobrevive / ganha / chega à mediana | 67% / 67% / 33% |

## Refresh 2026-12-07 (chain ~23:20–23:45 Lisboa, TAO = €141,69; vetor de incentivo)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,0739–0,0860 TAO (€10,47–12,19), oscila |
| Imunidade | 1,0 d |
| Top10 / top20 (UIDs, incentivo dos miners) | 10,3% / 17,5% |
| Maior coldkey: UIDs / share | 43 / 18,9% |
| Coldkeys conhecidas (presentes a −15 d) / coldkeys novas | 70,1% / 29,9% do incentivo |
| Rotação (hotkeys novas de coldkeys conhecidas) | 63,9% do incentivo |
| Sobrevivência coorte <7 d a −8,1 d: hotkey / coldkey nova | 33,5% / **58% (7/12)** (84% na coorte a −4,1 d) |
| Média temporal 14 d por idade do UID | 0–3 d €3,40; 3–7 d €4,66; 7–14 d €5,40; 14–30 d €4,87/dia |
| Primeiros dias de vida de um UID | primeiros 3 d €4,00 vs mais antigos €4,67 (~15–20% menos, não zero) |
| Por coldkey (média 14 d) | novas mediana €5,20/dia; conhecidas mediana €18,92/dia (~2,6 UIDs cada) |

Repo oficial: commit "20261207 - 0.6.9 final" (07/12). O moat não é de dados históricos (janela móvel de ~3 h simuladas, capital inicial igual); é de **escala/rotação** (grupos com muitas keys e estratégias afinadas). Líquido estimado conservador: caso base ≈ +€60 a +€80/mês; pessimista ≈ +€15; pode ser negativo se o desregisto de independentes for mais rápido do que a coorte de coldkeys novas indica. VPS: Hetzner CX33 €8,49 + IPv4 €0,50 = €8,99/mês sem IVA (stock limitado); CPX32 €30–36.

## Hardware / requisitos (fonte oficial)
- min_compute.yml miner: 4 cores, 4 GB RAM, 100 GB disk, no GPU  
  Fonte: `taos-im/sn-79 min_compute.yml`
- Custos recorrentes / notas: Sem APIs pagas. VPS pequeno: CPU 4 cores / 4 GB (min_compute.yml oficial), ~€6–10/mês (estimativa).

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Parcialmente. A pontuação usa uma janela rolante curta (~3 h simuladas) e todos começam com o mesmo capital, e os UIDs de 0–7 dias ganham ~0,95–1,03× a mediana. Mas é um torneio com muita rotação: só ~40% dos UIDs novos sobrevivem ~10 dias e ~19% ~17 dias. No Discord (07/12), a própria equipa diz que grupos que rodam keys têm cerca de 2/3 dos slots e da paga.

Evidência registada na baseline: Rolling ~3 simulated-hour scoring window, weekly new sim configs, equal starting capital; new miners scored from first cycle (FAQ). Tournament: ~28 regs/day, only 40% of fresh UIDs alive after ~10d, 19% after ~17d. Needs real trading edge.

## Discord
Ver [discord-notes/notes.md](../discord-notes/notes.md), #79 mvtrx: mudanças frequentes de pontuação (04/12), versão 0.6.9 (07/12) que retira o making credit em fills perdedores; key nova começa com "De-beta Eligible" a 0 até cobrir books suficientes durante um lookback de 3 h simuladas.

---
Dados: [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.
