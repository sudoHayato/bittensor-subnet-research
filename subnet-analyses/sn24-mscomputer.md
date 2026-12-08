# SN24 ms.computer

**Estado (2026-12-08, análise profunda): RED FLAG** — ver [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md). Antes: Estado (2026-12-06/07): CONDICIONAL-NÃO VERIFICADO (piorou após leitura do Discord)

## Links oficiais
- GitHub: https://github.com/misscomputer/mscomputer-miner
- Site: https://ms.computer
- X: https://x.com/ms_computer
- Taostats: https://taostats.io/subnets/24

## Métricas (snapshot 2026-12-06, TAO = €145,72)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,1000 TAO (€14,57) |
| Burn agora / -7d / -14d (TAO) | 0,1000 / 0,1247 / 0,1000 |
| Mineiros (UIDs sem validator permit) / a ganhar | 1023 / 1010 |
| Mediana bruta do mineiro a ganhar | €3,75/dia |
| Top 10 / top 20 UIDs (quota da emissão) | 38% / 40% |
| Coldkeys únicas / top 1 coldkey / top 5 coldkeys | 112 / 32% / 48% |
| Sobrevivência de UIDs novos ~10d / ~17d | 74% / 46% |
| Coldkeys novas (ausentes há 14d): nº / quota emissão | 50 / 22% |
| Hotkeys recentes de coldkeys conhecidas: nº / quota emissão | 483 / 27% |
| Coorte coldkeys novas @-7d: sobrevive / ganha / chega à mediana | 76% / 76% / 14% |

## Hardware / requisitos (fonte oficial)
- Linux server, Docker (amd64), iptables+root, static public IPv4/6, inbound TCP 8091/8094; sandbox lease group = 2 vCPU/6 GiB; typical 4 vCPU/16 GiB; qualification ~4h  
  Fonte: `misscomputer/mscomputer-miner docs/miner-quickstart.md, miner-oci-runtime.md`
- Custos recorrentes / notas: VPS Linux com Docker (amd64), root/iptables, IP público fixo, portas TCP 8091/8094; típico 4 vCPU / 16 GB. Qualificação ~4 h.

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Incerto. As coldkeys novas ganham perto da mediana (0,66–1,19×) e ~76% da coorte de coldkeys novas sobrevive 7 dias, mas a subnet foi relançada há ~3 semanas (a maioria dos UIDs tem <14 dias) e o código de pontuação do validador não é público (repositório do miner proprietário), por isso não é possível verificar moats. O rendimento por UID deve diluir à medida que entram mineiros.

Evidência registada na baseline: Subnet relaunched ~3 weeks ago (807/1009 UIDs <14d). New coldkeys earn ~median (0.66-1.19x). Validator scoring not public (proprietary miner repo) -> cannot verify moat; income per UID will dilute as miners join. Needs 4vCPU/16GB.

## Discord
Ver [discord-notes/notes.md](../discord-notes/notes.md), #24 mscomputer: queixas da comunidade de que as emissões não cobrem os custos das máquinas, mineiros qualificados sem sandboxes, incentivo a 0 após requalificação, incentivos em níveis fixos; mecânica de pagamento opaca.

---
Dados: [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.

## Análise profunda (2026-12-08)

Fonte: [ranking profundo de 2026-12-08](ranking-deep-2026-12-08.md).

**Veredicto:** 1 008 UIDs novos em 30 d (churn enorme), sobrevivência a 15 d 46%, mediana no dia 15 €0, distribuição muito enviesada (p75 €36/dia, mediana €5). Scoring não público; issue aberta sobre pesos em falta.

#### Coortes (coldkeys novas)

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 2 | 1,00/1,00/0,00/— | €0,00/€0,00/€0,00/— | €0,00 / €0,00 / €0,00 | €0,00 / €0,00 / €0,00 | — | 2 |
| ~20 d | 94 | 1,00/0,85/0,47/— | €3,00/€8,30/€0,00/— | €0,00 / €0,00 / €6,06 | €6,93 / €1,64 / €38,19 | 0,87 | 17 |
| ~10 d | 65 | 0,74/0,55/—/— | €5,76/€1,48/—/— | €1,54 / €0,00 / €16,43 | €3,50 / €0,98 / €28,31 | 0,40 | 7 |

#### Tendências (−30 / −20 / −10 / hoje)

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 5070 | 4298 | 4052 | 3592 |
| Registo (€) | 14,11 | 14,40 | 14,11 | 14,11 |
| Imunidade (dias) | 1,50 | 1,50 | 1,50 | 0,75 |
| top10 / top20 | 1,00 / 1,00 | 0,10 / 0,19 | 0,07 / 0,12 | 0,03 / 0,05 |
| ck1 / ck5 | 1,00 / 1,00 | 0,13 / 0,47 | 0,09 / 0,32 | 0,10 / 0,27 |
| Coldkeys / UIDs a ganhar | 1 / 4 | 50 / 310 | 112 / 951 | 99 / 802 |
| MinerBurned (−30/−20/−10/0 d) | 0,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 0,100 / mediana 0,100 / máx 0,132 TAO, coeficiente de variação 0,07. Rotação: 1008 UIDs novos em 30 d, 0,50 de coldkeys já presentes (rotação de chaves).

**Código oficial (misscomputer/mscomputer-miner):** Só existe o repo do miner; o código de scoring do validador **não é público** → mecânica desconhecida pelo código. Issue aberta: miners qualificados não recebem peso de um validador.

**Atividade da equipa (30 d):** 6 commits, último 03/12; 5 releases (v0.4.1 a 02/12). **Issues:** 1 aberta: #1 (16/11) "miners qualificados (v0.2.1) não recebem peso do UID 36".

**Custos e líquido:** CX43 8c/16GB. Re-registo amortizado ≈ €15,2/mês. Líquido base / conservador / p25: +€118 / −€32 / −€2.

**Discord:** TEAM encaminha queixas para tickets; pagamento opaco por qualificação/tiers.
