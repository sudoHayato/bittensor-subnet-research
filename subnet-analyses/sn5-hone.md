# SN5 Hone

**Estado (2026-12-08, análise profunda): RED FLAG** — ver [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md). Antes: Estado (2026-12-06/07): RED FLAG

## Links oficiais
- GitHub: https://github.com/hone-subnet-org/hone-subnet
- Site: https://honedashboard.com
- Taostats: https://taostats.io/subnets/5

## Métricas (snapshot 2026-12-06, TAO = €145,72)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,1969 TAO (€28,70) |
| Burn agora / -7d / -14d (TAO) | 0,1945 / 0,3840 / 0,2387 |
| Mineiros (UIDs sem validator permit) / a ganhar | 245 / 239 |
| Mediana bruta do mineiro a ganhar | €20,16/dia |
| Top 10 / top 20 UIDs (quota da emissão) | 7% / 14% |
| Coldkeys únicas / top 1 coldkey / top 5 coldkeys | 32 / 18% / 58% |
| Sobrevivência de UIDs novos ~10d / ~17d | 61% / 25% |
| Coldkeys novas (ausentes há 14d): nº / quota emissão | 15 / 8% |
| Hotkeys recentes de coldkeys conhecidas: nº / quota emissão | 107 / 46% |
| Coorte coldkeys novas @-7d: sobrevive / ganha / chega à mediana | 21% / 21% / 0% |

## Hardware / requisitos (fonte oficial)
- demo miner needs LLM API (Amazon Bedrock key) + public TCP port; pays per-task LLM cost  
  Fonte: `hone-subnet-org/hone-subnet docs/DEMO_MINER.md`
- Custos recorrentes / notas: Demo miner precisa de chave LLM (Amazon Bedrock) + porta TCP pública; custo LLM por tarefa.

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Não. 75–79% dos UIDs novos são removidos em 10–17 dias; top 10 coldkeys = 82%. Precisa de API LLM paga por tarefa. No Discord, a comunidade aponta a vantagem de custo de quem tem vários slots.

Evidência registada na baseline: 75-79% of fresh UIDs pruned within 10-17d; needs paid LLM API per task; top10 coldkeys 82%.

---
Dados: [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.

## Análise profunda (2026-12-08)

Fonte: [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md).

**Veredicto:** Ganha €5/dia nos primeiros dias e depois é desregistado: sobrevivência a 15 d 19%; imunidade 1,5 d. Rampa de 30 observações e só paga soluções 100% corretas. Custos de LLM por cima.

#### Coortes (coldkeys novas)

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 40 | 0,53/0,35/0,17/0,21 | €5,54/€0,00/€0,00/€0,00 | €0,00 / €0,00 / €0,00 | €2,29 / €1,34 / €5,28 | 0,39 | 0 |
| ~20 d | 33 | 0,30/0,24/0,21/— | €0,00/€0,00/€0,00/— | €0,00 / €0,00 / €0,00 | €1,57 / €0,83 / €8,13 | 0,31 | 0 |
| ~10 d | 19 | 0,37/0,26/—/— | €0,00/€0,00/—/— | €0,00 / €0,00 / €0,00 | €2,99 / €1,70 / €4,19 | 0,49 | 0 |

#### Tendências (−30 / −20 / −10 / hoje)

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 5041 | 5016 | 4975 | 4945 |
| Registo (€) | 56,87 | 57,94 | 59,04 | 18,94 |
| Imunidade (dias) | 1,50 | 1,50 | 1,50 | 1,50 |
| top10 / top20 | 0,07 / 0,13 | 0,07 / 0,14 | 0,07 / 0,14 | 0,07 / 0,14 |
| ck1 / ck5 | 0,20 / 0,61 | 0,21 / 0,60 | 0,21 / 0,62 | 0,15 / 0,58 |
| Coldkeys / UIDs a ganhar | 32 / 241 | 37 / 241 | 32 / 240 | 38 / 239 |
| MinerBurned (−30/−20/−10/0 d) | 0,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 0,134 / mediana 0,264 / máx 0,420 TAO, coeficiente de variação 0,26. Rotação: 162 UIDs novos em 30 d, 0,79 de coldkeys já presentes (rotação de chaves).

**Código oficial (hone-subnet-org/hone-subnet):** Problemas de programação (Rust/poliglota) com testes escondidos. Só recebe quem passa **todos** os testes (`rlvr/scoring/payment.py`); a velocidade é desempate e está desligada (floor 1,0 na policy). Os pesos seguem o **ranking**, não o score: o melhor recebe 1, o seguinte 0,995, etc. (`rank_decay 0,995`), com histórico rolante de 100 amostras e **rampa de 30 observações** para miners novos (o score é dividido por max(n,30)). Sem burn do dono (`owner_burn_share` tem de ser 0). Há lista `blocked_coldkeys` (25/11). O miner de demo usa a API Bedrock (Kimi), paga por token. Não é winner-take-all, mas é preciso resolver problemas difíceis de forma consistente.

**Atividade da equipa (30 d):** 14 commits desde 08/11, último 26/11; sem releases GitHub. Sem issues abertas sobre scoring.

**Custos e líquido:** CPU 4c/8GB Hetzner CX33 €8.99 (Contabo €4.50/12m); + LLM API UNKNOWN. Re-registo amortizado ≈ €30,7/mês. Líquido base / conservador / p25: +€29 / −€40 / −€5.

**Discord:** TEAM (owner): "several teams competing", testes mais duros. COMMUNITY: vantagem de custo de quem tem vários slots.
