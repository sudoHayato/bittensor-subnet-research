# SN107 Minos

**Estado (2026-12-08, análise profunda): RED FLAG** — ver [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md). Antes: Estado (2026-12-07): NÃO para orçamento pequeno / winner-heavy (nº 3 no [ranking de 2026-12-08](ranking-2026-12-08.md))

## Links oficiais
- Repo: https://github.com/minos-protocol/minos_subnet (último push 29/11/2026)
- Taostats: https://taostats.io/subnets/107

## Modelo (oficial)
- "Two incentive mechanisms": IM1 para os miners de variant calling; IM2 100% para a tesouraria dos app miners. Split on-chain `MechanismEmissionSplit` = [58981, 6554] ≈ 90% / 10%.
- Política "winner-heavy pruning dust": o vencedor da ronda leva `winner_weight`, os lugares #2..dust_top_n dividem o resto, e `burn_rate` vai para burn.
- Elegibilidade: ≥5 rondas válidas nas últimas 20.
- Submissões pagas extra: escada por coldkey (exemplo da doc: 0,01 → 0,02 → 0,04 TAO…); uma submissão grátis por hotkey por ronda.

## Métricas (chain, 2026-12-07 ~23:20–23:45 Lisboa, TAO = €141,69; vetor de incentivo)
| Métrica | Valor |
| --- | --- |
| Custo de registo | **0,99 TAO (€140,27)**, fixo |
| Imunidade | 14 400 blocos (2,0 d) |
| UIDs (máx.) | 100 |
| Miners / com incentivo >0 | 90 / 20 |
| Incentivo pago a miners não-dono | €6 778,8/dia |
| Burn da emissão dos miners | 0% |
| Top1 / top10 (UIDs) | **80,0%** / 94,2% |
| Coldkeys únicas (miners) / top5 coldkeys | 84 / 88,0% |
| UIDs novos <10 d: n / % com incentivo / mediana EUR/dia | 11 / 36% / €0 |
| Coldkeys novas (<~15 d): n / % a ganhar / mediana EUR/dia | 13 / 38% / €0 |
| Share do incentivo em coldkeys novas | 3,5% |
| Sobrevivência coldkey nova, coorte a −8,1 d | 83% (só 17% a ganhar) |

**Média temporal de 14 d** (57 amostras de 6 em 6 h): o vencedor (80%) alternou entre 12 coldkeys; as 4 maiores somam 41 amostras. Por idade do UID atual: 0–7 d, n=8, mediana €33,3/dia (7 de 8 pagos alguma vez); 7–14 d, n=4, mediana €14,3; ≥14 d, mediana €0. Por coldkey (média 14 d): top5 = 65%, top10 = 87%. Amostra pequena e enviesada pela sobrevivência.

## Hardware / requisitos (fonte oficial)
- min_compute.yml: CPU 4 núcleos, 8 GB RAM (16 GB para DeepVariant), 60 GB disco; Docker.
- Custos: registo €140 + VPS €9–36 + eventuais submissões pagas e LLM opcional.

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
O prémio de €6,8k/dia é grande, mas vai quase todo para um vencedor por ronda, e os vencedores são um grupo pequeno e rodado. Alguns miners recentes (2 d) estão na "dust" com €40–50/dia em média. O registo de €140 demora ~3–4 meses a recuperar com €33/dia, e isso só se o miner ficar na dust. Há risco de ficar com 0.

**Veredicto: não recomendado para quem começa do zero com orçamento pequeno.** Não é RED FLAG de sybil evidente, mas é winner-heavy.

## Discord
Ver [discord-notes/notes.md](../discord-notes/notes.md). Alegação de que miners usam agentes de código (Codex, Claude) em tarefas genómicas: não confirmado como custo obrigatório no repo (o miner submete configs de ferramentas de variant calling; o assistente de IA é opcional).

---
Dados: [`data/ranking_2026-12-08_derived.json`](../data/ranking_2026-12-08_derived.json), [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.

## Análise profunda (2026-12-08)

Fonte: [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md).

**Veredicto:** Vencedor da ronda leva quase tudo; newcomers €0; registo €139,73; top1 coldkey = 80%.

#### Coortes (coldkeys novas)

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 3 | 1,00/1,00/1,00/1,00 | €0,00/€0,00/€0,00/€0,00 | €0,00 / €0,00 / €0,00 | €0,64 / €0,32 / €0,70 | 14,55 | 1 |
| ~20 d | 5 | 0,80/0,80/1,00/— | €0,00/€0,00/€0,00/— | €0,00 / €0,00 / €0,00 | €0,00 / €0,00 / €8,08 | 2,76 | 3 |
| ~10 d | 4 | 1,00/0,75/—/— | €0,00/€0,00/—/— | €0,00 / €0,00 / €6,49 | €0,00 / €0,00 / €6,97 | 1,05 | 3 |

#### Tendências (−30 / −20 / −10 / hoje)

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 12160 | 11634 | 8693 | 6751 |
| Registo (€) | 139,73 | 139,73 | 139,73 | 139,73 |
| Imunidade (dias) | 2,00 | 2,00 | 2,00 | 2,00 |
| top10 / top20 | 0,94 / 1,00 | 0,94 / 1,00 | 0,94 / 1,00 | 0,94 / 1,00 |
| ck1 / ck5 | 0,80 / 0,88 | 0,79 / 0,87 | 0,80 / 0,88 | 0,80 / 0,88 |
| Coldkeys / UIDs a ganhar | 20 / 20 | 20 / 20 | 20 / 20 | 20 / 20 |
| MinerBurned (−30/−20/−10/0 d) | 0,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 0,990 / mediana 0,990 / máx 1,228 TAO, coeficiente de variação 0,03. Rotação: 27 UIDs novos em 30 d, 0,07 de coldkeys já presentes (rotação de chaves).

**Código oficial (minos-protocol/minos_subnet):** Variant calling genómico (GATK/DeepVariant). Rondas de ~72 min; elegibilidade = 5 rondas válidas nas últimas 20. **O vencedor da ronda leva `winner_weight`** (winner-heavy) e #2…N dividem "dust" geométrico; `burn_rate` para o dono; valores vivos só na config da rede (não no repo). Um vencedor por coldkey.

**Atividade da equipa (30 d):** 2 commits, último 29/11; última release v0.3.0 (09/2026). Sem issues abertas sobre scoring.

**Custos e líquido:** CX43 (DeepVariant 16 GB). Re-registo amortizado ≈ €0,0/mês. Líquido base / conservador / p25: −€16 / −€16 / −€16.

**Discord:** Miners usam agentes de código (Codex/Claude); custo de API.
