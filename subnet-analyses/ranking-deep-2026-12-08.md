# Ranking profundo de subnets para um newcomer (2026-12-08)

Análise de 25 subnets: as 21 que passaram o F2 no ranking completo, mais 4 borderline com amostras pequenas (SN117, SN38, SN18, SN25). A SN50 e a SN92 aparecem com as mesmas métricas de chain; o code dive delas está em [deepdive-sn50-sn92-2026-12-08.md](deepdive-sn50-sn92-2026-12-08.md) e os veredictos daqui seguem-no.

**Pergunta:** um newcomer limpo, com orçamento pequeno (CPU barato ou 1 GPU barata), consegue ganhar de forma sustentável?

## 0. Top executivo

| # | Subnet | Veredicto | Registo hoje | Sobrev. 15 d | €/dia newcomer: base (média de vida) / conservador (dia 15) / p25 | Infra €/mês | Líquido €/mês base / conservador / p25 |
|---|---|---|---|---|---|---|---|
| 1 | SN13 Data Universe | **MARGINAL / RED FLAG de moat** | €0,22 | 0,87 (n=87) | €1,61 / €2,24 / €1,20 | €9,0 | +€39 / +€58 / +€27 (antes de APIs de scraping) |
| 2 | SN92 REAX | **RED FLAG a partir de 11/12 (code dive)** | €70,57 | 0,95 (n=20) | €12,86 / €9,36 / €6,06 | €148,0 | +€231 / +€126 / +€27 (3090, histórico); 4090: +€151 / +€46 / −€53. **Após 11/12: negativo** (code dive) |
| 3 | SN50 Synth | **RED FLAG (code dive)** | €11,46 | 0,79 (n=14) | €4,45 / €0,00 / €1,49 | €9,0 | +€120 / −€14 / +€31. Code dive: ≈ −€3/mês + registo |
| 4 | SN67 Harnyx | **RED FLAG** | €0,07 | 0,54 (n=39) | €3,30 / €2,57 / €0,09 | €9,0 | +€90 / +€68 / −€6 (antes de LLM/API) |
| 5 | SN41 Almanac | **RED FLAG para iniciante (pay-to-play)** | €14,11 | 1,00 (n=6) | €4,31 / €4,37 / €1,14 | €0,0 | n/d (custos de API/trading não observáveis) |
| 6 | SN18 Zeus | **RED FLAG** | €141,14 | 1,00 (n=4) | €1,16 / €0,89 / €0,67 | €16,5 | +€18 / +€10 / +€4 |
| 7 | SN79 MVTRX (taos) | **RED FLAG (desce de CONDICIONAL fraco)** | €12,85 | 0,47 (n=66) | €2,47 / €0,00 / €0,29 | €9,0 | +€51 / −€23 / −€14 |
| 8 | SN24 ms.computer | **RED FLAG** | €14,11 | 0,46 (n=96) | €4,99 / €0,00 / €0,99 | €16,5 | +€118 / −€32 / −€2 |
| 9 | SN28 SayGM (gm) | **RED FLAG para iniciante (custo real desconhecido)** | €27,85 | 1,00 (n=37) | €26,29 / €0,00 / €13,60 | €41,0 | n/d (custos de API/trading não observáveis) |
| 10 | SN5 Hone | **RED FLAG** | €18,94 | 0,19 (n=73) | €2,30 / €0,00 / €1,15 | €9,0 | +€29 / −€40 / −€5 (antes de LLM/API) |
| 11 | SN22 Desearch | **RED FLAG** | €0,13 | 0,15 (n=141) | €0,90 / €0,00 / €0,53 | €9,0 | +€18 / −€9 / +€7 |
| 12 | SN31 rec4ll (Recall) | **RED FLAG** | €139,73 | 0,25 (n=253) | €4,61 / €0,00 / €2,92 | €30,0 | −€101 / −€240 / −€152 |
| 13 | SN32 ItsAI | **RED FLAG** | €5,00 | 0,73 (n=33) | €3,57 / €4,00 / €0,52 | €228,0 | −€124 / −€111 / −€215 |
| 14 | SN45 AlphaRidge | **RED FLAG** | €0,07 | 0,34 (n=101) | €0,09 / €0,00 / €0,01 | €9,0 | −€6 / −€9 / −€9 |
| 15 | SN101 Tag101 | **RED FLAG (confirmado)** | €3,00 | 0,33 (n=57) | €0,26 / €0,00 / €0,08 | €9,0 | −€5 / −€13 / −€11 |
| 16 | SN114 bitts.io (ex-SOMA) | **RED FLAG** | €70,57 | 0,83 (n=42) | €0,06 / €0,04 / €0,04 | €9,0 | −€31 / −€32 / −€32 |
| 17 | SN107 Minos | **RED FLAG** | €139,73 | 1,00 (n=8) | €0,00 / €0,00 / €0,00 | €16,5 | −€16 / −€16 / −€16 |
| 18 | SN81 Reliquary | **RED FLAG** | €0,07 | 1,00 (n=5) | €2,24 / €0,00 / €0,00 | €296,0 | −€229 / −€296 / −€296 |
| 19 | SN39 Kokoah | **RED FLAG para iniciante (pay-to-play)** | €0,07 | 0,86 (n=14) | €0,00 / €0,00 / €0,00 | €0,0 | n/d (custos de API/trading não observáveis) |
| 20 | SN51 lium.io | **RED FLAG (precisa de GPU própria)** | €70,57 | 1,00 (n=6) | €10,32 / €0,00 / €1,28 | n/d | n/d / n/d / n/d |
| 21 | SN106 Nodexo | **RED FLAG** | €0,07 | 1,00 (n=4) | €0,00 / €0,00 / €0,00 | n/d | n/d / n/d / n/d |
| 22 | SN19 blockmachine | **FORA DO FILTRO (hardware)** | €141,14 | 1,00 (n=6) | €11,21 / €13,36 / €8,01 | n/d | n/d / n/d / n/d |
| 23 | SN117 everyframe.studio | **RED FLAG (custos desconhecidos + ToS)** | €7,06 | 1,00 (n=4) | €0,39 / €0,00 / €0,00 | n/d | n/d / n/d / n/d |
| 24 | SN38 ChronoLLM | **RED FLAG** | €104,44 | 1,00 (n=1) | €36,86 / €0,00 / €18,43 | n/d | n/d / n/d / n/d |
| 25 | SN25 UR | **RED FLAG** | €0,07 | 1,00 (n=11) | €8,60 / €3,58 / €0,00 | n/d | n/d / n/d / n/d |

**Leitura honesta:** nenhuma das 25 subnets passa como "newcomer limpo ganha de forma sustentável". Com líquido positivo nos três casos (fora a SN92 histórica) só há a **SN13**, apenas **antes** dos custos de scraping (desconhecidos; já deram prejuízo ao utilizador) e com ~€2/dia, e a **SN18**, com +€4 a +€18/mês, mas 95% vai para o vencedor e o registo de €141 demora meses a pagar. A **SN92** foi a melhor pela chain nos últimos 30 dias (+€231 / +€126 / +€27 por mês com RTX 3090), mas o code dive dedicado mostra que a pool s1-fast acaba a 11/12, por isso esses números não se repetem. A **SN50** é NO-GO pelo code dive. Todas as outras são RED FLAG.

### Mudanças face ao ranking completo (manhã de 08/12)

- **SN92**: de CONDICIONAL para **RED FLAG a partir de 11/12**. A chain de 30 d confirma o passado (coortes n=27, sobrevivência 95% a 15 d), mas o MinerBurned caiu 0,62→~0 há ~12 d e as pools antigas acabam a 11/12 (code dive).
- **SN50**: de CONDICIONAL para **RED FLAG** (code dive: regime BX, top 5 leva 80–93%). A chain concorda: mediana no dia 15 = €0.
- **SN79**: de "CONDICIONAL fraco" para **RED FLAG** (sobrevivência a 15 d 47%, coorte de ~10 d pior).
- **SN28**: correção. O TDX é alugado na Phala (~€41/mês), não é exclusão de hardware. O validador (`gm-validator`) paga, no máximo, o valor em USD servido, que o miner pagou ao fornecedor: lucro = margem de sourcing → **RED FLAG para iniciante**.
- **SN67** e **SN101**: pareciam candidatas; a história de 30 d mostra que as coortes recentes não ganham (SN67) ou são todas desregistadas em ≤3 dias (SN101).
- **SN13**: volta como "marginal" (paga plana ~€2/dia), sem mudar o RED FLAG de moat já conhecido.
- **SN81**: MinerBurned passou de ~1,0 para 0 há ~4 dias: regime novo, mas exige 2 GPUs.

### Mudanças recentes de regras e regras fora do GitHub (as outras 23)

- **SN13**: reset de credibilidade P2P v19 a 07/12 (corpos Reddit inflacionados desde 06/12); resets frequentes são a norma.
- **SN5**: lista `blocked_coldkeys` na policy (25/11) e rampa de 30 observações para miners novos (13/11).
- **SN22**: limites de claims por hotkey e bloqueios de 30 s (24/11); issue aberta (04/12) sobre os pesos por volume pago.
- **SN24**: scoring do validador **não público** (só o repo do miner); issue de miners qualificados sem peso.
- **SN28**: o finalizador de épocas operado pela gm é a fonte da verdade off-chain (artefactos em S3); o validador não re-verifica custos.
- **SN31**: TEAM subiu o min_burn 0,25→0,99 TAO (03/12, "temporário") e planeia **TEE/Intel TDX** obrigatório.
- **SN32**: quota do Humanizer subiu 20%→35% a 05/12 (decisão do dono); bundle do rei público 12 h após coroação (30/11).
- **SN39**: sem saldo mínimo desde 27/11; desde 30/11 as taxas só contam no próprio dia e o crédito antigo desaparece até 14/12.
- **SN41**: Market Scoring v2 (orçamento = taxas cobradas); a pool geral está a ser retirada (score desligado).
- **SN45**: v4.3.0 (25/11) mudou scoops para pagar por antecedência; 4.3.2 (26/11) baixou o custo de scoops falhados.
- **SN51**: tetos de GPUs paradas subsidiadas cortados para H100/H200/RTX PRO 6000 (07/12); taxas idle de H200 baixadas (07/12).
- **SN67**: política de campeão "f1-gap-v1" com retenção decrescente; muitos commits diários (149 em 30 d).
- **SN79**: release 0.6.9 com 384 livros (04–07/12); issue aberta a pedir a config efetiva de scoring.
- **SN81**: MinerBurned 1,0→0 por volta de 04/12 e 913 commits em 30 d; parte dos pagamentos passa por um "collector" off-weights (D+2).
- **SN101**: repo parado desde 14/10 — o validador em produção pode não corresponder ao GitHub; coortes novas todas desregistadas desde ~20 d.
- **SN106**: repo parado desde 23/07 — idem (live code desconhecido).
- **SN107**: `winner_weight`, `dust_decay` e `burn_rate` vêm da config de rede (`/scoring/network-config`), **fora do GitHub**; versão de scoring v1/v2 publicada centralmente.
- **SN114**: produto novo (ex-SOMA → bitts.io); BurnRatio definido fora do doc.
- **SN117**: coordenador central decide jobs e valores; releases quase diárias (v1.3.7 a 08/12).
- **SN38**: limiares e constantes em `api.sn38.chronollm.com/config`, fora do GitHub.
- **SN18**: burns do dono aplicados a partir de valores remotos (`burn_manager.py`); MinerBurned oscilou 0–0,6 até ~17/11.
- **SN19**: release v0.3.3 a 07/12.
- **SN25**: parâmetros mudados por "amendments" assinados; no lançamento só 10% da alocação de miners vai para fornecedores.

## 1. Método

- **Chain (nó de arquivo):** `get_all_metagraphs_info` a cada 3 600 blocos (12 h), 77 snapshots do bloco 9 675 313 (2026-12-08 ~05:33 Lisboa) até −38 dias. `MinerBurned` a cada 5 dias (8 pontos) e diário onde mudou.
- **Coortes por coldkey:** coldkeys novas (sem presença na subnet ≥7 dias antes do registo) cujo primeiro UID de miner foi registado em janelas de 5 dias centradas em ~30, ~20 e ~10 dias atrás. Sobrevivência aos 3/7/15/30 d = a coldkey ainda tem um UID de miner (pode voltar a subir se re-registar). €/dia = soma do incentivo dos UIDs de miner da coldkey; desregistado = €0.
- **€/dia** = incentivo × fator alpha calibrado por snapshot (mediana emissão/incentivo em UIDs só com incentivo; fallback `(tempo+1) × alpha_out × 0,41`) × 7200/(tempo+1) × moving price da época × TAO €141,14 (CoinGecko 08/12 05:32). Bruto, sem slippage.
- **Base** = mediana da média de vida (desde o registo até hoje, mortos = 0) das três coortes juntas. **Conservador** = mediana do ganho no dia 15. **p25** = percentil 25 da média de vida.
- **Líquido €/mês** = €/dia × 30 − infraestrutura − registo × (1 − sobrevivência 15 d) / 15 × 30. O primeiro registo não está incluído (ver payback).
- **Tempo até ao 1.º incentivo**: resolução de 12 h (valores <0,5 d = já ganhava no primeiro snapshot após o registo).
- **Concentração**: top10/top20 = quota dos 10/20 UIDs que mais ganham no pago a miners (fora dono e validadores); ck1/ck5 = quota da maior/5 maiores coldkeys. **Rotação** = UIDs registados nos últimos 30 d cujas coldkeys já estavam na subnet há ≥7 d.
- **Preços** (08/12, sem IVA salvo indicação): Contabo Cloud VPS 10 4 vCPU/8 GB €4,50/mês em 12 meses com impostos (contabo.com via easyhosting.app 05/12); OVH VPS-2 2027 4 vCPU/8 GB €8,49 sem compromisso (ovhcloud.com via infrarabbit.com 08/12); Hetzner CX33 €8,49 + IPv4 €0,50, CX43 €15,99, CX53 €29,49 (trackvps.com/cloudtally.eu). RunPod (página de preços 08/12): RTX 3090 community $0,22/h, RTX 4090 desde $0,34/h, A5000 $0,16/h. Vast.ai: RTX 3090 mediana $0,20–0,24/h, RTX 4090 $0,45–0,47/h (vast.ai/pricing; aliteq.com e aicomputeradar.dev 08/12). 730 h/mês; $1 ≈ €0,92. Phala tdx.small ≈ €41/mês.
- **Código**: repos oficiais clonados a 08/12; commits contados desde 08/11; issues e releases pela API pública do GitHub.
- **Limites**: amostras pequenas em várias subnets (n indicado); uma coldkey nova pode ser um operador antigo; custos de API/LLM/scraping não são observáveis on-chain; as regras mudam com frequência.

## 2. Por subnet

### SN13 Data Universe — MARGINAL / RED FLAG de moat

**Veredicto:** Paga quase plana (top10 = 4,9%) e estável: newcomers ~€1,6–2,2/dia com 87% de sobrevivência a 15 d. Líquido +€27…+€58 só **antes** de APIs de scraping (desconhecidas) e já causou prejuízo ao utilizador; credibilidade^2,5 e resets frequentes.

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 85 | 1,00/1,00/0,87/0,94 | €2,05/€2,18/€2,32/€1,95 | €2,06 / €2,03 / €2,06 | €1,73 / €1,47 / €2,13 | 0,40 | 0 |
| ~20 d | 2 | 0,00/1,00/1,00/— | €0,00/€1,87/€0,77/— | €1,03 / €0,51 / €1,54 | €0,76 / €0,68 / €0,84 | 0,33 | 0 |
| ~10 d | 18 | 0,56/0,17/—/— | €0,44/€0,00/—/— | €0,00 / €0,00 / €0,00 | €0,84 / €0,54 / €1,17 | 0,25 | 2 |

**Tendências (−30 / −20 / −10 / hoje):**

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

### SN92 REAX — RED FLAG a partir de 11/12 (code dive)

**Veredicto:** Pela chain foi a melhor dos últimos 30 d: Coortes de 30 d: sobrevivência 95% a 15 d e mediana €9–13/dia. Mas: o MinerBurned caiu de ~0,62 para ~0 há ~12 dias (parte do ganho recente pode ser temporária), a coorte de ~30 d (entrou quando o burn era ~0,62) nunca passou de ~€1/dia de mediana, contra €19 hoje na de ~10 d — o resultado depende muito de quando se entra e em que pool. O code dive dedicado (deepdive-sn50-sn92-2026-12-08.md) mostra que as pools antigas, incluindo a s1-fast (a única para 24 GB), **acabam a 11/12 às 14:00 Lisboa**; depois há pots por modelo e TEE obrigatório, com ≈ €1,4–7,5/dia estimados → líquido negativo com 3090/4090. Os números históricos abaixo não se repetem.

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 6 | 1,00/1,00/1,00/0,67 | €0,82/€0,69/€0,29/€0,89 | €0,33 / €0,00 / €0,83 | €1,06 / €0,65 / €6,12 | 0,22 | 0 |
| ~20 d | 14 | 1,00/1,00/0,93/— | €9,99/€8,40/€15,42/— | €8,69 / €0,00 / €34,42 | €13,63 / €8,04 / €16,12 | 0,42 | 1 |
| ~10 d | 7 | 1,00/1,00/—/— | €29,63/€28,48/—/— | €19,26 / €19,20 / €19,26 | €25,13 / €21,64 / €27,73 | 0,56 | 0 |

**Tendências (−30 / −20 / −10 / hoje):**

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 3932 | 3370 | 7566 | 7232 |
| Registo (€) | 70,57 | 70,57 | 87,22 | 70,57 |
| Imunidade (dias) | 1,00 | 1,00 | 1,00 | 1,00 |
| top10 / top20 | 0,23 / 0,44 | 0,24 / 0,46 | 0,55 / 0,68 | 0,52 / 0,69 |
| ck1 / ck5 | 0,13 / 0,36 | 0,12 / 0,36 | 0,25 / 0,52 | 0,23 / 0,49 |
| Coldkeys / UIDs a ganhar | 111 / 204 | 99 / 180 | 127 / 231 | 131 / 230 |
| MinerBurned (−30/−20/−10/0 d) | 0,618 | 0,616 | 0,001 | 0,001 |

Registo em 30 d: mín 0,500 / mediana 0,500 / máx 0,913 TAO, coeficiente de variação 0,17. Rotação: 95 UIDs novos em 30 d, 0,18 de coldkeys já presentes (rotação de chaves).

**Código oficial (ver deepdive-sn50-sn92-2026-12-08.md):** Code dive no relatório dedicado: as pools antigas (incluindo s1-fast) acabam a 11/12 14:00 Lisboa; depois pots por modelo e TEE obrigatório. Antes disso: pools GPU 80% (s1-fast 35 / s1-pro 65), s1-lite 15% (GPU ≥8 GB), s1-cpu 5% (≥4 cores/4 GB); a pool de cada miner não se vê na chain. MinerBurned caiu de ~0,62 para ~0 há ~12 dias.

**Atividade da equipa (30 d):** ver code dive dedicado (commits quase diários). Sem issues abertas sobre scoring.

**Custos e líquido:** RTX 3090 RunPod community $0.22/h (4090 €228). Re-registo amortizado ≈ €7,1/mês. Líquido base / conservador / p25: +€231 / +€126 / +€27. (Números históricos; após 11/12 o code dive estima ≈ −€50/mês com 3090 e ≈ −€250/mês com 4090.)

**Discord:** COMMUNITY: regras mudam sem aviso; TEE opcional.

### SN50 Synth — RED FLAG (code dive)

**Veredicto:** Média de vida €4,45/dia, mas mediana no dia 15 = €0 (n=14). O code dive dedicado mostra o regime "BX" desde 25/11 (regras em synth.arbos.life): o top 5 de cada pot leva 80–93% e o newcomer típico fica em keep-alive (≈ €0,20/dia) → ≈ −€3/mês mais o registo.

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 5 | 1,00/1,00/0,40/0,50 | €0,20/€1,71/€0,00/€0,00 | €0,00 / €0,00 / €0,00 | €2,51 / €2,47 / €16,95 | 0,45 | 0 |
| ~20 d | 9 | 1,00/1,00/1,00/— | €0,08/€0,40/€0,00/— | €0,18 / €0,00 / €10,45 | €3,06 / €1,39 / €4,72 | 2,32 | 0 |
| ~10 d | 21 | 1,00/1,00/—/— | €1,45/€0,62/—/— | €1,53 / €0,18 / €18,68 | €6,29 / €1,59 / €46,00 | 1,26 | 0 |

**Tendências (−30 / −20 / −10 / hoje):**

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 1019 | 1128 | 2167 | 2625 |
| Registo (€) | 112,91 | 112,91 | 112,91 | 11,46 |
| Imunidade (dias) | 9,10 | 9,10 | 9,10 | 9,10 |
| top10 / top20 | 0,14 / 0,24 | 0,14 / 0,25 | 0,77 / 0,92 | 0,74 / 0,89 |
| ck1 / ck5 | 0,15 / 0,50 | 0,22 / 0,57 | 0,21 / 0,53 | 0,23 / 0,62 |
| Coldkeys / UIDs a ganhar | 48 / 239 | 48 / 223 | 33 / 76 | 72 / 123 |
| MinerBurned (−30/−20/−10/0 d) | 0,220 | 0,220 | 0,000 | 0,000 |

Registo em 30 d: mín 0,004 / mediana 0,800 / máx 1,205 TAO, coeficiente de variação 0,34. Rotação: 157 UIDs novos em 30 d, 0,31 de coldkeys já presentes (rotação de chaves).

**Código oficial (ver deepdive-sn50-sn92-2026-12-08.md):** Code dive no relatório dedicado (não duplicado aqui): o código de `synth-subnet` já não decide pagamentos; regime "BX" desde 25/11 com regras em synth.arbos.life (validador sn50-validator); top 5 de cada pot leva 80–93%; 50% do registo fica como colateral.

**Atividade da equipa (30 d):** ver code dive dedicado. Sem issues abertas sobre scoring.

**Custos e líquido:** CX33 (CPU). Re-registo amortizado ≈ €4,8/mês. Líquido base / conservador / p25: +€120 / −€14 / +€31.

**Discord:** TEAM: bugs de scoring; COMMUNITY: peso 0 → desregisto; ~18 chaves novas/dia.

### SN67 Harnyx — RED FLAG

**Veredicto:** A coorte de ~30 d ganhou bem (média de vida €12,5/dia), mas as de ~20 e ~10 d ganham ~€0 (mediana hoje €0) e 80% vai para o campeão. Tendência a piorar para quem entra agora; custos de LLM/pesquisa por cima.

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 32 | 0,84/0,72/0,59/0,56 | €14,68/€17,38/€13,31/€0,00 | €0,00 / €0,00 / €3,62 | €12,50 / €1,97 / €37,61 | 0,31 | 5 |
| ~20 d | 7 | 0,86/0,29/0,29/— | €4,03/€0,00/€0,00/— | €0,00 / €0,00 / €0,00 | €0,27 / €0,21 / €13,33 | 0,66 | 1 |
| ~10 d | 10 | 1,00/1,00/—/— | €0,00/€0,00/—/— | €0,00 / €0,00 / €0,00 | €0,23 / €0,00 / €0,50 | 0,70 | 4 |

**Tendências (−30 / −20 / −10 / hoje):**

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

### SN41 Almanac — RED FLAG para iniciante (pay-to-play)

**Veredicto:** Não é mineração: é rebate de taxas de trading na Polymarket + bónus de PnL. Os €/dia da chain são em grande parte devolução das taxas pagas; exige capital em risco. Amostra n=8.

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 1 | 1,00/1,00/1,00/— | €0,00/€60,01/€156,18/— | €315,71 / €315,71 / €315,71 | €122,62 / €122,62 / €122,62 | 7,21 | 0 |
| ~20 d | 5 | 1,00/1,00/1,00/— | €0,07/€0,31/€0,00/— | €0,40 / €0,00 / €254,37 | €3,41 / €0,11 / €150,19 | 1,87 | 0 |
| ~10 d | 2 | 1,00/1,00/—/— | €0,08/€9,52/—/— | €6,11 / €3,05 / €9,16 | €3,34 / €2,41 / €4,27 | 1,78 | 0 |

**Tendências (−30 / −20 / −10 / hoje):**

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 4702 | 112 | 3698 | 2784 |
| Registo (€) | 14,11 | 14,11 | 14,11 | 14,11 |
| Imunidade (dias) | 2,00 | 2,00 | 2,00 | 2,00 |
| top10 / top20 | 0,21 / 0,41 | 0,53 / 0,64 | 0,38 / 0,64 | 0,70 / 0,92 |
| ck1 / ck5 | 0,02 / 0,11 | 0,25 / 0,57 | 0,05 / 0,22 | 0,11 / 0,44 |
| Coldkeys / UIDs a ganhar | 131 / 174 | 59 / 88 | 108 / 144 | 118 / 154 |
| MinerBurned (−30/−20/−10/0 d) | 0,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 0,100 / mediana 0,100 / máx 0,125 TAO, coeficiente de variação 0,03. Rotação: 28 UIDs novos em 30 d, 0,21 de coldkeys já presentes (rotação de chaves).

**Código oficial (corvxai/almanac):** Duas vias: Market (trading na Polymarket via almanac.market, taxa 1% em cada compra) e Forecasting (agentes; créditos pagos no portal). Market v2 (`src/validator/market/scoring.py`): **orçamento por época = taxas cobradas (1% do volume)**; score = quota_volume^0,65 × quota_PnL^0,35 com decaimento 0,93/época em 30 dias; cap 20% por trader; piso de devolução 0,57 das taxas num dia de perda; sobra vai para burn (UID 46). Em palavras simples: um **rebate de taxas + bónus por lucro**; precisa de capital em risco.

**Atividade da equipa (30 d):** 25 commits, último 07/12; sem releases. Sem issues abertas sobre scoring.

**Custos e líquido:** capital Polymarket + taxa 1% nas compras. Re-registo amortizado ≈ €0,0/mês. Líquido base / conservador / p25: n/d / n/d / n/d.

**Discord:** Trading em mercados de previsão.

### SN18 Zeus — RED FLAG

**Veredicto:** 95% para o vencedor. Newcomers ganham ~€0,9–1,2/dia; registo €141 → payback >150 dias. Duas coldkeys novas que ganham ~€300/dia são as vencedoras, não o newcomer típico.

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 2 | 1,00/1,00/1,00/1,00 | €1,27/€1,00/€0,88/€0,69 | €0,95 / €0,95 / €0,95 | €0,88 / €0,73 / €1,02 | 0,18 | 0 |
| ~20 d | 2 | 1,00/1,00/1,00/— | €267,55/€200,04/€322,90/— | €304,38 / €152,35 / €456,40 | €265,12 / €137,45 / €392,79 | 0,38 | 0 |
| ~10 d | 1 | 1,00/1,00/—/— | €0,96/€0,48/—/— | €0,70 / €0,70 / €0,70 | €0,67 / €0,67 / €0,67 | 0,65 | 0 |

**Tendências (−30 / −20 / −10 / hoje):**

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 892 | 773 | 1190 | 1096 |
| Registo (€) | 141,14 | 141,14 | 141,14 | 141,14 |
| Imunidade (dias) | 9,10 | 9,10 | 9,10 | 9,10 |
| top10 / top20 | 0,96 / 0,99 | 0,97 / 0,99 | 0,99 / 0,99 | 0,98 / 0,99 |
| ck1 / ck5 | 0,38 / 0,96 | 0,26 / 0,96 | 0,62 / 0,94 | 0,56 / 0,94 |
| Coldkeys / UIDs a ganhar | 19 / 26 | 21 / 28 | 26 / 33 | 25 / 32 |
| MinerBurned (−30/−20/−10/0 d) | 0,016 | 0,441 | 0,000 | 0,000 |

Registo em 30 d: mín 0,100 / mediana 1,000 / máx 1,000 TAO, coeficiente de variação 0,34. Rotação: 8 UIDs novos em 30 d, 0,00 de coldkeys já presentes (rotação de chaves).

**Código oficial (Orpheus-AI/Zeus):** Previsão meteorológica vs ERA5. `reward.py`/`constants.py`: **o melhor miner leva 95%** (`PERCENTAGE_GOING_TO_WINNER = 0.95`), o resto 5% em escala logarítmica. `burn_manager.py` aplica burns do dono definidos remotamente. min_compute: CPU 4c/16 GB.

**Atividade da equipa (30 d):** 1 commit, último 23/11; release v2.1.5 (23/11). Sem issues abertas sobre scoring.

**Custos e líquido:** CX43 (min_compute 4c/16GB). Re-registo amortizado ≈ €0,0/mês. Líquido base / conservador / p25: +€18 / +€10 / +€4. Payback do registo inicial ao ritmo base: ~231 dias.

**Discord:** COMMUNITY: 50% da emissão para uma "Innovation Wallet" (sem resposta); validador ausente desde ~28/11.

### SN79 MVTRX (taos) — RED FLAG (desce de CONDICIONAL fraco)

**Veredicto:** Sobrevivência a 15 d 47% e mediana no dia 15 = €0; a coorte de ~10 d está pior (30% vivos aos 7 d). Base +€51 mas conservador −€23.

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 45 | 0,73/0,49/0,42/0,38 | €6,97/€0,00/€0,00/€0,00 | €0,00 / €0,00 / €20,58 | €4,13 / €1,30 / €23,33 | 0,34 | 1 |
| ~20 d | 21 | 0,67/0,57/0,57/— | €8,55/€1,63/€0,00/— | €0,00 / €0,00 / €0,00 | €4,39 / €0,41 / €13,81 | 0,46 | 1 |
| ~10 d | 23 | 0,39/0,30/—/— | €0,00/€0,00/—/— | €0,00 / €0,00 / €0,00 | €0,29 / €0,07 / €1,26 | 0,47 | 2 |

**Tendências (−30 / −20 / −10 / hoje):**

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 1224 | 1349 | 1156 | 1144 |
| Registo (€) | 18,25 | 11,93 | 7,80 | 12,85 |
| Imunidade (dias) | 1,00 | 1,00 | 1,00 | 1,00 |
| top10 / top20 | 0,10 / 0,19 | 0,14 / 0,24 | 0,09 / 0,16 | 0,10 / 0,17 |
| ck1 / ck5 | 0,16 / 0,48 | 0,10 / 0,41 | 0,13 / 0,44 | 0,21 / 0,42 |
| Coldkeys / UIDs a ganhar | 44 / 249 | 46 / 244 | 45 / 244 | 54 / 247 |
| MinerBurned (−30/−20/−10/0 d) | 0,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 0,055 / mediana 0,089 / máx 0,170 TAO, coeficiente de variação 0,30. Rotação: 254 UIDs novos em 30 d, 0,85 de coldkeys já presentes (rotação de chaves).

**Código oficial (taos-im/sn-79):** `taos/im/validator/reward.py`: Kappa-3 (desempenho ajustado ao risco de queda) em livros de ordens simulados (384 livros na 0.6.9), fator de P&L realizado numa janela de lookback, mais GenTRX; duas pools (trading + training). Gate de atividade e shrinkage de skill: exige skill consistente em muitos livros. Histórico ponderado. TEAM (Discord): grupos rotativos têm ~2/3 dos slots/paga.

**Atividade da equipa (30 d):** 6 commits de release, último 07/12 (0.6.9). **Issues:** 1 aberta: #7 (25/11) pedido de clarificação da versão do validador e da config de 256 livros.

**Custos e líquido:** CX33 (min_compute 4c/4GB). Re-registo amortizado ≈ €13,6/mês. Líquido base / conservador / p25: +€51 / −€23 / −€14.

**Discord:** TEAM: grupos rotativos com ~2/3 dos slots/paga.

### SN24 ms.computer — RED FLAG

**Veredicto:** 1 008 UIDs novos em 30 d (churn enorme), sobrevivência a 15 d 46%, mediana no dia 15 €0, distribuição muito enviesada (p75 €36/dia, mediana €5). Scoring não público; issue aberta sobre pesos em falta.

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 2 | 1,00/1,00/0,00/— | €0,00/€0,00/€0,00/— | €0,00 / €0,00 / €0,00 | €0,00 / €0,00 / €0,00 | — | 2 |
| ~20 d | 94 | 1,00/0,85/0,47/— | €3,00/€8,30/€0,00/— | €0,00 / €0,00 / €6,06 | €6,93 / €1,64 / €38,19 | 0,87 | 17 |
| ~10 d | 65 | 0,74/0,55/—/— | €5,76/€1,48/—/— | €1,54 / €0,00 / €16,43 | €3,50 / €0,98 / €28,31 | 0,40 | 7 |

**Tendências (−30 / −20 / −10 / hoje):**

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

### SN28 SayGM (gm) — RED FLAG para iniciante (custo real desconhecido)

**Veredicto:** Os €26/dia brutos são, pelo código, ≤ ao valor em USD servido aos compradores, que o miner pagou ao fornecedor. O lucro é só a margem de sourcing; com pool sobre-subscrito paga-se < $1 por $1. Precisa de capital para tokens + Phala. Não é exclusão por hardware.

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 22 | 1,00/1,00/1,00/1,00 | €1,11/€3,95/€0,00/€0,00 | €1,52 / €0,00 / €30,01 | €14,44 / €5,02 / €22,59 | 0,34 | 0 |
| ~20 d | 15 | 1,00/1,00/1,00/— | €24,55/€0,00/€0,00/— | €0,00 / €0,00 / €52,61 | €30,26 / €23,50 / €95,70 | 0,63 | 1 |
| ~10 d | 14 | 1,00/1,00/—/— | €27,53/€32,33/—/— | €32,67 / €0,97 / €53,78 | €76,67 / €58,89 / €101,57 | 0,33 | 0 |

**Tendências (−30 / −20 / −10 / hoje):**

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 8291 | 8403 | 7559 | 6133 |
| Registo (€) | 27,85 | 27,85 | 27,85 | 27,85 |
| Imunidade (dias) | 0,50 | 0,50 | 0,50 | 0,50 |
| top10 / top20 | 0,61 / 0,78 | 0,60 / 0,76 | 0,42 / 0,59 | 0,40 / 0,55 |
| ck1 / ck5 | 0,44 / 0,64 | 0,24 / 0,52 | 0,19 / 0,39 | 0,11 / 0,31 |
| Coldkeys / UIDs a ganhar | 77 / 88 | 109 / 127 | 87 / 108 | 104 / 124 |
| MinerBurned (−30/−20/−10/0 d) | 0,001 | 0,001 | 0,001 | 0,001 |

Registo em 30 d: mín 0,197 / mediana 0,197 / máx 0,234 TAO, coeficiente de variação 0,04. Rotação: 134 UIDs novos em 30 d, 0,12 de coldkeys já presentes (rotação de chaves).

**Código oficial (taostat/gm-miner, taostat/gm-validator):** **Revenda de API de LLM.** O miner traz chaves pagas (Anthropic/OpenAI/…) e uma conta Phala (CVM Intel TDX alugada, `tdx.small`/`tdx.medium`). Declara um desconto sobre o retalho. Validador (`taostat/gm-validator`, `alpha_economics.py`): `peso_i = consumed_usd_i / pool_usd`, com `pool_usd = emissão × 0,41 × preço do alpha`; se a procura é menor que o pool o resto vai para burn (UID do dono); se é maior, renormaliza para baixo. Ou seja: **recebes em alpha, no máximo, o valor em dólares que serviste**, e pagaste o upstream do teu bolso. O lucro é a margem entre o que pagas ao fornecedor e o que te é pago (MinerBurned ~0 → pool sobre-subscrito → paga < $1 por $1 servido). Correção ao ranking anterior: o TDX é **alugado** (Phala ~€41/mês), não exige hardware próprio — o problema é económico, não de hardware.

**Atividade da equipa (30 d):** gm-miner 31 commits, último 08/12; 10 releases (v0.6.6-dev a 08/12); gm-validator ativo (push 02/12). Sem issues abertas sobre scoring.

**Custos e líquido:** Phala tdx.small ~€41 + gasto em API upstream (≈ receita bruta). Re-registo amortizado ≈ €0,0/mês. Líquido base / conservador / p25: n/d / n/d / n/d.

**Discord:** Dono = Taostats (mogmachine). Sem info de mineração no Discord.

### SN5 Hone — RED FLAG

**Veredicto:** Ganha €5/dia nos primeiros dias e depois é desregistado: sobrevivência a 15 d 19%; imunidade 1,5 d. Rampa de 30 observações e só paga soluções 100% corretas. Custos de LLM por cima.

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 40 | 0,53/0,35/0,17/0,21 | €5,54/€0,00/€0,00/€0,00 | €0,00 / €0,00 / €0,00 | €2,29 / €1,34 / €5,28 | 0,39 | 0 |
| ~20 d | 33 | 0,30/0,24/0,21/— | €0,00/€0,00/€0,00/— | €0,00 / €0,00 / €0,00 | €1,57 / €0,83 / €8,13 | 0,31 | 0 |
| ~10 d | 19 | 0,37/0,26/—/— | €0,00/€0,00/—/— | €0,00 / €0,00 / €0,00 | €2,99 / €1,70 / €4,19 | 0,49 | 0 |

**Tendências (−30 / −20 / −10 / hoje):**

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

### SN22 Desearch — RED FLAG

**Veredicto:** Sobrevivência a 15 d 15%; média de vida €0,90/dia; proxies/ScrapingDog pagos.

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 80 | 0,71/0,61/0,25/0,46 | €0,28/€0,90/€0,00/€0,00 | €0,00 / €0,00 / €0,00 | €0,85 / €0,51 / €1,31 | 0,32 | 0 |
| ~20 d | 61 | 0,84/0,43/0,02/— | €3,49/€0,00/€0,00/— | €0,00 / €0,00 / €0,00 | €0,95 / €0,56 / €1,31 | 0,35 | 0 |
| ~10 d | 3 | 0,67/0,67/—/— | €35,51/€32,03/—/— | €33,15 / €16,57 / €35,67 | €30,82 / €15,41 / €31,18 | 0,37 | 1 |

**Tendências (−30 / −20 / −10 / hoje):**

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

### SN31 rec4ll (Recall) — RED FLAG

**Veredicto:** Pagamento igual por fallback; sobrevivência a 15 d 25%; registo €139,73 (min_burn 0,99) → re-registo come tudo (−€101 base).

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 7 | 1,00/1,00/0,43/0,00 | €0,00/€0,00/€0,00/€0,00 | €0,00 / €0,00 / €0,00 | €2,00 / €1,85 / €2,11 | 9,18 | 0 |
| ~20 d | 246 | 0,84/0,60/0,24/— | €8,25/€8,24/€0,00/— | €0,00 / €0,00 / €0,00 | €3,53 / €2,28 / €5,40 | 0,45 | 0 |
| ~10 d | 165 | 0,92/0,85/—/— | €7,89/€6,92/—/— | €6,85 / €6,85 / €6,85 | €7,00 / €6,55 / €7,19 | 0,42 | 0 |

**Tendências (−30 / −20 / −10 / hoje):**

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 1334 | 1559 | 1841 | 1712 |
| Registo (€) | 334,63 | 58,60 | 55,13 | 139,73 |
| Imunidade (dias) | 0,69 | 0,69 | 0,69 | 0,69 |
| top10 / top20 | 1,00 / 1,00 | 0,09 / 0,18 | 0,04 / 0,09 | 0,04 / 0,08 |
| ck1 / ck5 | 0,17 / 0,83 | 0,01 / 0,05 | 0,00 / 0,02 | 0,00 / 0,02 |
| Coldkeys / UIDs a ganhar | 6 / 6 | 118 / 118 | 241 / 241 | 250 / 250 |
| MinerBurned (−30/−20/−10/0 d) | 0,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 0,250 / mediana 0,415 / máx 2,371 TAO, coeficiente de variação 0,75. Rotação: 250 UIDs novos em 30 d, 0,30 de coldkeys já presentes (rotação de chaves).

**Código oficial (rec4ll-main/recall-validator, rec4ll-main/recall-miner):** `recall-validator` (`docs/MASTER.md`, `allocation_v3.py`): unidades por trabalho; **"se nenhum miner ganha unidades, as 100 unidades dividem-se igualmente por todos"** → o pagamento quase igual atual é este fallback. Só uma hotkey por coldkey ganha. TEAM: min_burn subiu 0,25→0,99 TAO (temporário); TDX planeado.

**Atividade da equipa (30 d):** validator 4 + miner 10 commits; releases 22/11 e 02/12. Sem issues abertas sobre scoring.

**Custos e líquido:** CX53 16c/32GB (min_compute 8c/32GB/200GB). Re-registo amortizado ≈ €209,6/mês. Líquido base / conservador / p25: −€101 / −€240 / −€152. Payback do registo inicial ao ritmo base: ~39 dias.

**Discord:** TEAM 03/12: min_burn 0,25→0,99 TAO temporário; TDX planeado.

### SN32 ItsAI — RED FLAG

**Veredicto:** Deteção exige GPU 24 GB (~€228/mês) para ganhar ~€3,6–4/dia; Humanizer é rei-leva-85%.

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 20 | 1,00/0,90/0,80/0,62 | €4,49/€4,45/€4,29/€2,58 | €2,45 / €0,00 / €2,64 | €3,77 / €3,54 / €22,41 | 0,38 | 0 |
| ~20 d | 13 | 0,38/0,62/0,62/— | €0,00/€3,97/€3,28/— | €0,00 / €0,00 / €2,70 | €3,22 / €0,08 / €3,63 | 0,62 | 1 |
| ~10 d | 4 | 0,50/0,25/—/— | €0,00/€0,00/—/— | €0,00 / €0,00 / €7,32 | €0,04 / €0,00 / €8,56 | 0,28 | 2 |

**Tendências (−30 / −20 / −10 / hoje):**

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

### SN45 AlphaRidge — RED FLAG

**Veredicto:** Corrida pelo primeiro a reportar; newcomers ganham ~€0,09/dia; sobrevivência a 15 d 34%.

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 41 | 0,85/0,49/0,29/0,38 | €1,25/€0,00/€0,00/€0,00 | €0,00 / €0,00 / €0,78 | €0,47 / €0,10 / €1,43 | 0,41 | 1 |
| ~20 d | 60 | 0,62/0,52/0,37/— | €0,00/€0,00/€0,00/— | €0,00 / €0,00 / €0,00 | €0,04 / €0,01 / €0,27 | 0,34 | 7 |
| ~10 d | 10 | 0,90/0,60/—/— | €0,04/€0,03/—/— | €0,00 / €0,00 / €2,12 | €0,04 / €0,01 / €2,06 | 0,83 | 3 |

**Tendências (−30 / −20 / −10 / hoje):**

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 316 | 446 | 150 | 453 |
| Registo (€) | 1,42 | 0,07 | 0,07 | 0,07 |
| Imunidade (dias) | 1,00 | 1,00 | 1,00 | 1,00 |
| top10 / top20 | 0,06 / 0,12 | 0,32 / 0,47 | 0,69 / 0,82 | 0,43 / 0,57 |
| ck1 / ck5 | 0,33 / 0,85 | 0,35 / 0,71 | 0,37 / 0,82 | 0,17 / 0,49 |
| Coldkeys / UIDs a ganhar | 8 / 242 | 95 / 189 | 36 / 144 | 98 / 225 |
| MinerBurned (−30/−20/−10/0 d) | 0,652 | 0,499 | 0,809 | 0,358 |

Registo em 30 d: mín 0,001 / mediana 0,001 / máx 0,030 TAO, coeficiente de variação 1,87. Rotação: 227 UIDs novos em 30 d, 0,53 de coldkeys já presentes (rotação de chaves).

**Código oficial (Team-Rizzo/alpharidge-ai):** Miners encontram eventos novos na web e submetem claims com URL. **O primeiro a reportar ganha o evento** (winner-take-all por evento). pontos = preço do tier (3/12) × confiança da fonte × idade; scoops 5× se confirmados, 2× de dívida se não. Quota = pontos / max(total, capacidade); abaixo da capacidade o resto queima (UID 189). Multiplicador de qualidade por coldkey começa em 0,8×. Só CPU.

**Atividade da equipa (30 d):** 30 commits, último 01/12 (versões 4.2.1→4.3.3 no histórico). Sem issues abertas sobre scoring.

**Custos e líquido:** CX33 (CPU). Re-registo amortizado ≈ €0,1/mês. Líquido base / conservador / p25: −€6 / −€9 / −€9.

**Discord:** —

### SN101 Tag101 — RED FLAG (confirmado)

**Veredicto:** A coorte de ~30 d ganha €18,8/dia, mas **todas** as coldkeys novas das coortes de ~20 e ~10 d foram desregistadas em ≤3 dias (0% de sobrevivência). Repo parado desde 14/10; bug de herança de score aberto; suspeita de farm.

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 31 | 0,68/0,68/0,58/0,72 | €18,89/€15,80/€22,24/€21,40 | €18,76 / €0,00 / €24,29 | €19,48 / €0,31 / €25,86 | 0,30 | 0 |
| ~20 d | 26 | 0,00/0,00/0,04/— | €0,00/€0,00/€0,00/— | €0,00 / €0,00 / €0,00 | €0,11 / €0,05 / €0,19 | 0,34 | 0 |
| ~10 d | 6 | 0,00/0,00/—/— | €0,00/€0,00/—/— | €0,00 / €0,00 / €0,00 | €0,21 / €0,09 / €0,32 | 0,45 | 0 |

**Tendências (−30 / −20 / −10 / hoje):**

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 1364 | 1339 | 1249 | 1184 |
| Registo (€) | 3,39 | 1,76 | 3,64 | 3,00 |
| Imunidade (dias) | 1,00 | 1,00 | 1,00 | 1,00 |
| top10 / top20 | 0,05 / 0,10 | 0,05 / 0,10 | 0,06 / 0,11 | 0,05 / 0,09 |
| ck1 / ck5 | 0,54 / 0,70 | 0,56 / 0,71 | 0,57 / 0,71 | 0,52 / 0,68 |
| Coldkeys / UIDs a ganhar | 26 / 242 | 36 / 243 | 26 / 240 | 25 / 242 |
| MinerBurned (−30/−20/−10/0 d) | 0,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 0,010 / mediana 0,026 / máx 0,097 TAO, coeficiente de variação 0,53. Rotação: 132 UIDs novos em 30 d, 0,90 de coldkeys já presentes (rotação de chaves).

**Código oficial (tag101-ai/tag101):** Tagging de posts do X por consenso (sinal de cluster × validade × utilidade). `chain/weights.py`: **softmax** sobre scores em [0,1] (razão máx/mín ≤ e → quase plano entre quem pontua); burn desligado. `min_compute.yml`: CPU 2–4 cores, 8 GB. Issue #11: o novo miner herda o score do antigo do mesmo UID.

**Atividade da equipa (30 d):** 0 commits desde 08/11; último 14/10/2026 (parado ~55 dias). **Issues:** 2 abertas; #11 (08/11) "o scoreboard mantém o score de um UID depois da troca de hotkey (o novo miner herda o score do antigo)".

**Custos e líquido:** CX33 (min_compute 2-4c/8GB). Re-registo amortizado ≈ €4,0/mês. Líquido base / conservador / p25: −€5 / −€13 / −€11.

**Discord:** COMMUNITY: alegada farm de 116 hotkeys (consistente com a chain).

### SN114 bitts.io (ex-SOMA) — RED FLAG

**Veredicto:** Winner-take-all por elemento; newcomers €0,04–0,06/dia; registo €70,57.

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 31 | 1,00/1,00/0,87/0,80 | €0,09/€0,09/€0,08/€0,00 | €0,00 / €0,00 / €0,00 | €0,07 / €0,04 / €0,29 | 1,05 | 1 |
| ~20 d | 11 | 1,00/0,64/0,73/— | €0,00/€0,08/€0,00/— | €0,00 / €0,00 / €0,00 | €0,03 / €0,01 / €0,06 | 5,51 | 3 |
| ~10 d | 2 | 1,00/1,00/—/— | €0,09/€0,09/—/— | €0,08 / €0,08 / €0,08 | €0,07 / €0,07 / €0,07 | 1,65 | 0 |

**Tendências (−30 / −20 / −10 / hoje):**

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 1800 | 4338 | 2068 | 540 |
| Registo (€) | 35,28 | 70,57 | 70,57 | 70,57 |
| Imunidade (dias) | 0,69 | 0,69 | 0,69 | 0,69 |
| top10 / top20 | 1,00 / 1,00 | 1,00 / 1,00 | 0,99 / 0,99 | 0,99 / 0,99 |
| ck1 / ck5 | 0,60 / 1,00 | 0,53 / 1,00 | 0,99 / 0,99 | 0,99 / 0,99 |
| Coldkeys / UIDs a ganhar | 30 / 65 | 7 / 7 | 82 / 225 | 29 / 64 |
| MinerBurned (−30/−20/−10/0 d) | 0,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 0,250 / mediana 0,500 / máx 0,604 TAO, coeficiente de variação 0,27. Rotação: 162 UIDs novos em 30 d, 0,33 de coldkeys já presentes (rotação de chaves).

**Código oficial (DendriteHQ/SOMA):** Agentes de código estilo SWE-bench. A emissão divide-se em 7 "elementos" (triplo 0,25, três pares 0,15, três singles 0,10) e **em cada elemento só ganha o melhor** (`docs/miner/INCENTIVE_MECHANISM.md`) × (1 − BurnRatio). Winner-take-all.

**Atividade da equipa (30 d):** 7 commits, último 17/11; última release v1.0.0 (05/2026). Sem issues abertas sobre scoring.

**Custos e líquido:** CPU + inferência LLM do agente UNKNOWN. Re-registo amortizado ≈ €24,0/mês. Líquido base / conservador / p25: −€31 / −€32 / −€32. Payback do registo inicial ao ritmo base: nunca (ganho < custo).

**Discord:** Ex-SOMA, produto novo.

### SN107 Minos — RED FLAG

**Veredicto:** Vencedor da ronda leva quase tudo; newcomers €0; registo €139,73; top1 coldkey = 80%.

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 3 | 1,00/1,00/1,00/1,00 | €0,00/€0,00/€0,00/€0,00 | €0,00 / €0,00 / €0,00 | €0,64 / €0,32 / €0,70 | 14,55 | 1 |
| ~20 d | 5 | 0,80/0,80/1,00/— | €0,00/€0,00/€0,00/— | €0,00 / €0,00 / €0,00 | €0,00 / €0,00 / €8,08 | 2,76 | 3 |
| ~10 d | 4 | 1,00/0,75/—/— | €0,00/€0,00/—/— | €0,00 / €0,00 / €6,49 | €0,00 / €0,00 / €6,97 | 1,05 | 3 |

**Tendências (−30 / −20 / −10 / hoje):**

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

### SN81 Reliquary — RED FLAG

**Veredicto:** 2 GPUs 24 GB (~€296/mês) e newcomers com mediana €0 hoje; MinerBurned 1,0→0 há 4 dias (regime novo, reavaliar daqui a 2 semanas).

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 3 | 1,00/1,00/1,00/1,00 | €4,76/€0,00/€0,00/€32,25 | €0,00 / €0,00 / €19,11 | €11,30 / €5,65 / €31,93 | 0,67 | 1 |
| ~20 d | 2 | 1,00/1,00/1,00/— | €0,02/€0,00/€0,00/— | €0,00 / €0,00 / €0,00 | €1,12 / €0,56 / €1,68 | 0,69 | 1 |
| ~10 d | 2 | 1,00/1,00/—/— | €0,00/€0,21/—/— | €0,00 / €0,00 / €0,00 | €7,07 / €3,53 / €10,60 | 0,48 | 1 |

**Tendências (−30 / −20 / −10 / hoje):**

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 210 | 230 | 480 | 163 |
| Registo (€) | 0,07 | 0,07 | 0,07 | 0,07 |
| Imunidade (dias) | 1,50 | 1,50 | 1,50 | 1,50 |
| top10 / top20 | 0,40 / 0,56 | 0,42 / 0,61 | 0,64 / 0,86 | 0,60 / 0,72 |
| ck1 / ck5 | 0,35 / 0,85 | 0,27 / 0,72 | 0,19 / 0,67 | 0,28 / 0,77 |
| Coldkeys / UIDs a ganhar | 9 / 91 | 16 / 78 | 17 / 67 | 26 / 74 |
| MinerBurned (−30/−20/−10/0 d) | 0,903 | 0,887 | 0,759 | 0,000 |

Registo em 30 d: mín 0,001 / mediana 0,001 / máx 0,001 TAO, coeficiente de variação 0,11. Rotação: 82 UIDs novos em 30 d, 0,56 de coldkeys já presentes (rotação de chaves).

**Código oficial (reliquadotai/reliquary):** Rollouts de RL (Qwen3-4B) com provas GRAIL em GPU (`docs/mining.md`: 1–2 GPUs ≥24 GB; referência = GPUs separadas para geração e prova). Score por **EMA com α≈0,027 por janela** (rampa lenta, ~72 janelas); slots não usados queimam. MinerBurned passou de ~0,9–1,0 para **0 há ~4 dias** — regime novo, dados de ganho ainda não refletem.

**Atividade da equipa (30 d):** 913 commits, último 08/12 (mudança constante). Sem issues abertas sobre scoring.

**Custos e líquido:** 2x RTX 3090 RunPod community $0.22/h. Re-registo amortizado ≈ €0,0/mês. Líquido base / conservador / p25: −€229 / −€296 / −€296.

**Discord:** COMMUNITY: só 10% da emissão para a tarefa base; GPU.

### SN39 Kokoah — RED FLAG para iniciante (pay-to-play)

**Veredicto:** Comprar emissão com taxas na Hyperliquid; mediana das coortes = €0; quem ganha tem capital e volume.

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 6 | 0,50/0,50/0,67/0,00 | €0,00/€0,00/€0,00/€0,00 | €0,00 / €0,00 / €0,00 | €0,00 / €0,00 / €0,00 | 16,14 | 5 |
| ~20 d | 8 | 1,00/0,88/1,00/— | €0,00/€0,00/€0,00/— | €0,00 / €0,00 / €0,00 | €0,00 / €0,00 / €0,00 | 2,17 | 7 |
| ~10 d | 8 | 1,00/0,88/—/— | €42,08/€0,00/—/— | €0,00 / €0,00 / €92,92 | €51,17 / €0,00 / €109,27 | 1,32 | 3 |

**Tendências (−30 / −20 / −10 / hoje):**

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 0 | 823 | 336 | 2546 |
| Registo (€) | 0,07 | 0,07 | 0,07 | 0,07 |
| Imunidade (dias) | 2,08 | 2,08 | 2,08 | 2,08 |
| top10 / top20 | — / — | 1,00 / 1,00 | 1,00 / 1,00 | 1,00 / 1,00 |
| ck1 / ck5 | — / — | 0,72 / 1,00 | 0,94 / 1,00 | 0,37 / 0,99 |
| Coldkeys / UIDs a ganhar | 0 / 0 | 2 / 2 | 2 / 2 | 9 / 9 |
| MinerBurned (−30/−20/−10/0 d) | 1,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 0,001 / mediana 0,001 / máx 0,001 TAO, coeficiente de variação 0,09. Rotação: 89 UIDs novos em 30 d, 0,08 de coldkeys já presentes (rotação de chaves).

**Código oficial (kokoahdotcom/kokoah-subnet):** Miner = trader na Hyperliquid ligado à hotkey, que negoceia via builder code da Kokoah (taxa 0,045%). **80% da emissão dividida pelas taxas pagas no dia** (linear), 20% para skill só após ≥30 dias de histórico com 95% de confiança. Sem saldo mínimo desde 27/11; qualificação = 3 trades somando $1 000. É **comprar emissão com taxas** + risco de mercado; precisa de capital.

**Atividade da equipa (30 d):** 158 commits, último 03/12; sem releases. Sem issues abertas sobre scoring.

**Custos e líquido:** capital de trading na Hyperliquid + taxas 0.045% Kokoah + taxas HL. Re-registo amortizado ≈ €0,0/mês. Líquido base / conservador / p25: n/d / n/d / n/d.

**Discord:** Exige capital de trading; leaderboard público.

### SN51 lium.io — RED FLAG (precisa de GPU própria)

**Veredicto:** Subsídio para GPUs paradas abaixo do preço de aluguer e com tetos por modelo; alugar para re-alugar dá prejuízo.

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 2 | 1,00/1,00/1,00/— | €0,00/€302,06/€0,00/— | €0,00 / €0,00 / €0,00 | €5,21 / €2,60 / €7,81 | 7,05 | 1 |
| ~20 d | 4 | 1,00/1,00/1,00/— | €9,64/€6,69/€0,00/— | €11,92 / €5,59 / €18,25 | €11,65 / €1,76 / €21,09 | 2,59 | 0 |
| ~10 d | 1 | 1,00/1,00/—/— | €11,55/€17,62/—/— | €65,57 / €65,57 / €65,57 | €10,32 / €10,32 / €10,32 | 1,74 | 0 |

**Tendências (−30 / −20 / −10 / hoje):**

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 11898 | 12095 | 16155 | 10106 |
| Registo (€) | 70,57 | 70,57 | 70,57 | 70,57 |
| Imunidade (dias) | 0,69 | 0,69 | 0,69 | 0,69 |
| top10 / top20 | 0,79 / 0,94 | 0,75 / 0,89 | 0,74 / 0,90 | 0,74 / 0,90 |
| ck1 / ck5 | 0,19 / 0,61 | 0,14 / 0,52 | 0,15 / 0,54 | 0,19 / 0,56 |
| Coldkeys / UIDs a ganhar | 60 / 60 | 62 / 62 | 75 / 76 | 68 / 69 |
| MinerBurned (−30/−20/−10/0 d) | 0,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 0,500 / mediana 0,500 / máx 0,573 TAO, coeficiente de variação 0,02. Rotação: 25 UIDs novos em 30 d, 0,04 de coldkeys já presentes (rotação de chaves).

**Código oficial (Datura-ai/lium-io):** Miners fornecem máquinas GPU para aluguer. GPU alugada ganha pelo preço de aluguer; GPU **parada** recebe subsídio ancorado no preço por modelo (comentário no código: uma 4090 parada recebe ~53% do preço alugado) e **com tetos por modelo na rede inteira** (4090/3090/A5000/A4000/L4: 10 máquinas single; H100/H200 cortados para 5 a 07/12). Precisa de host bare-metal/VM com Docker; alugar no RunPod/Vast para re-alugar aqui dá prejuízo por construção.

**Atividade da equipa (30 d):** 488 commits, último 08/12; 10 releases (v2.19.0 a 07/12). **Issues:** 12 abertas; #571 colateral (0,14 TAO) perdido após remove-executor (antiga, 2025).

**Custos e líquido:** GPU própria bare-metal (alugar para re-alugar = prejuízo). Re-registo amortizado ≈ €0,0/mês. Líquido base / conservador / p25: n/d / n/d / n/d.

**Discord:** Nada relevante.

### SN106 Nodexo — RED FLAG

**Veredicto:** GPU própria; newcomers €0; repo parado desde 07/2026.

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 3 | 1,00/1,00/1,00/1,00 | €0,00/€0,00/€0,00/€0,00 | €0,00 / €0,00 / €0,00 | €0,00 / €0,00 / €0,00 | — | 3 |
| ~20 d | 1 | 1,00/1,00/1,00/— | €0,00/€0,00/€0,00/— | €0,00 / €0,00 / €0,00 | €0,00 / €0,00 / €0,00 | — | 1 |
| ~10 d | 1 | 1,00/1,00/—/— | €0,00/€0,00/—/— | €0,00 / €0,00 / €0,00 | €0,00 / €0,00 / €0,00 | — | 1 |

**Tendências (−30 / −20 / −10 / hoje):**

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 106 | 409 | 289 | 274 |
| Registo (€) | 0,07 | 0,07 | 0,07 | 0,07 |
| Imunidade (dias) | 0,69 | 0,69 | 0,69 | 0,69 |
| top10 / top20 | 1,00 / 1,00 | 1,00 / 1,00 | 1,00 / 1,00 | 1,00 / 1,00 |
| ck1 / ck5 | 0,45 / 0,94 | 0,36 / 0,99 | 0,45 / 1,00 | 0,35 / 0,95 |
| Coldkeys / UIDs a ganhar | 6 / 6 | 6 / 6 | 5 / 5 | 7 / 7 |
| MinerBurned (−30/−20/−10/0 d) | 0,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 0,001 / mediana 0,001 / máx 0,001 TAO, coeficiente de variação 0,00. Rotação: 13 UIDs novos em 30 d, 0,23 de coldkeys já presentes (rotação de chaves).

**Código oficial (nodexo-ai/nodexo):** Marketplace de GPU. Score = preço de mercado da GPU × utilização × fiabilidade, gates duros, subsídio parado 20% (`scorer.py`). GPUs suportadas: H100, A100 80 GB, A6000, RTX 4090 (1). Precisa de host Docker com nvidia-smi. Repo parado desde 07/2026.

**Atividade da equipa (30 d):** 0 commits; último 23/07/2026 (repo parado ~4,5 meses). Sem issues abertas sobre scoring.

**Custos e líquido:** GPU própria (H100/A100/A6000/4090) com Docker. Re-registo amortizado ≈ €0,0/mês. Líquido base / conservador / p25: n/d / n/d / n/d.

**Discord:** Executores GPU (5090/B200).

### SN19 blockmachine — FORA DO FILTRO (hardware)

**Veredicto:** Os newcomers ganham bem (mediana hoje €20/dia, 100% vivos), mas exige nós archive/full (TB, banda) e registo €141; top-5 por chain leva 90%.

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 1 | 1,00/1,00/1,00/— | €0,00/€10,43/€4,54/— | €15,14 / €15,14 / €15,14 | €7,31 / €7,31 / €7,31 | 4,31 | 0 |
| ~20 d | 5 | 1,00/1,00/1,00/— | €8,51/€21,51/€22,18/— | €3,53 / €0,72 / €23,11 | €17,15 / €4,43 / €103,45 | 2,94 | 0 |
| ~10 d | 4 | 1,00/1,00/—/— | €0,00/€26,12/—/— | €28,22 / €22,83 / €105,66 | €11,21 / €10,47 / €55,53 | 3,58 | 0 |

**Tendências (−30 / −20 / −10 / hoje):**

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 2979 | 3074 | 3059 | 2994 |
| Registo (€) | 141,14 | 141,14 | 141,14 | 141,14 |
| Imunidade (dias) | 3,00 | 3,00 | 3,00 | 3,00 |
| top10 / top20 | 0,85 / 0,99 | 0,91 / 0,99 | 0,79 / 0,97 | 0,89 / 0,98 |
| ck1 / ck5 | 0,21 / 0,59 | 0,26 / 0,70 | 0,21 / 0,55 | 0,22 / 0,64 |
| Coldkeys / UIDs a ganhar | 24 / 24 | 27 / 27 | 34 / 35 | 29 / 30 |
| MinerBurned (−30/−20/−10/0 d) | 0,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 1,000 / mediana 1,000 / máx 1,231 TAO, coeficiente de variação 0,03. Rotação: 23 UIDs novos em 30 d, 0,00 de coldkeys já presentes (rotação de chaves).

**Código oficial (taostat/blockmachine-validator, taostat/blockmachine-miner):** Miners correm nós RPC (archive/full). Paga ~90% aos 5 melhores archive por chain e 10% aos 10 melhores full nodes (top-N). Hardware real (TB de disco, banda): fora do filtro.

**Atividade da equipa (30 d):** validator 8 + miner 13 commits, último 07/12; 2 releases (v0.3.3 a 07/12). Sem issues abertas sobre scoring.

**Custos e líquido:** archive/full nodes, multi-TB: fora do filtro. Re-registo amortizado ≈ €0,0/mês. Líquido base / conservador / p25: n/d / n/d / n/d.

**Discord:** COMMUNITY: só 3 archive + 10 full nodes elegíveis no topo.

### SN117 everyframe.studio — RED FLAG (custos desconhecidos + ToS)

**Veredicto:** Revenda de APIs de geração com autorização dos fornecedores; mediana dos newcomers €0 (n=7).

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 4 | 1,00/1,00/1,00/1,00 | €0,00/€0,00/€0,00/€35,41 | €0,00 / €0,00 / €143,68 | €1,44 / €0,00 / €40,48 | 12,00 | 2 |
| ~20 d | 0 | — | — | — | — | — | — |
| ~10 d | 3 | 1,00/1,00/—/— | €0,00/€0,00/—/— | €0,00 / €0,00 / €30,79 | €0,39 / €0,20 / €4,56 | 4,15 | 1 |

**Tendências (−30 / −20 / −10 / hoje):**

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 565 | 183 | 111 | 1459 |
| Registo (€) | 7,06 | 7,06 | 7,06 | 7,06 |
| Imunidade (dias) | 3,00 | 3,00 | 3,00 | 3,00 |
| top10 / top20 | 0,76 / 0,99 | 0,77 / 1,00 | 0,91 / 1,00 | 1,00 / 1,00 |
| ck1 / ck5 | 0,25 / 0,83 | 0,22 / 0,73 | 0,32 / 0,88 | 0,39 / 0,99 |
| Coldkeys / UIDs a ganhar | 11 / 26 | 12 / 25 | 10 / 21 | 8 / 17 |
| MinerBurned (−30/−20/−10/0 d) | 0,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 0,050 / mediana 0,050 / máx 0,069 TAO, coeficiente de variação 0,05. Rotação: 23 UIDs novos em 30 d, 0,26 de coldkeys já presentes (rotação de chaves).

**Código oficial (everyframe-studio/everyframe-miner):** Worker atestado na cloud (Phala) que recebe jobs de imagem/vídeo e chama as APIs do miner (Google, Kling, Seedance, …). O miner paga as APIs e dá desconto sobre a recompensa base; custo de hosting só aparece no deploy (desconhecido). Os termos exigem **autorização de revenda dos fornecedores** ("uma chave de API não é aprovação"). Scoring do validador não está no repo.

**Atividade da equipa (30 d):** 183 commits, último 08/12; 10 releases (v1.3.7 a 08/12). Sem issues abertas sobre scoring.

**Custos e líquido:** VM atestada (Phala) + APIs de geração; custo UNKNOWN. Re-registo amortizado ≈ €0,0/mês. Líquido base / conservador / p25: n/d / n/d / n/d.

**Discord:** Só promoção.

### SN38 ChronoLLM — RED FLAG

**Veredicto:** Top 10 com decaimento (52/23/12%); n=2; registo €104; exige treinar um LLM.

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 1 | 1,00/1,00/1,00/— | €0,00/€0,00/€0,00/— | €0,00 / €0,00 / €0,00 | €0,00 / €0,00 / €0,00 | — | 1 |
| ~20 d | 0 | — | — | — | — | — | — |
| ~10 d | 1 | 1,00/0,00/—/— | €0,00/€0,00/—/— | €0,00 / €0,00 / €0,00 | €73,72 / €73,72 / €73,72 | 3,83 | 0 |

**Tendências (−30 / −20 / −10 / hoje):**

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 522 | 466 | 390 | 380 |
| Registo (€) | 104,44 | 104,44 | 104,44 | 104,44 |
| Imunidade (dias) | 7,00 | 7,00 | 7,00 | 7,00 |
| top10 / top20 | 1,00 / 1,00 | 1,00 / 1,00 | 1,00 / 1,00 | 1,00 / 1,00 |
| ck1 / ck5 | 0,61 / 0,99 | 0,85 / 1,00 | 0,92 / 1,00 | 0,49 / 1,00 |
| Coldkeys / UIDs a ganhar | 6 / 8 | 5 / 8 | 2 / 4 | 4 / 5 |
| MinerBurned (−30/−20/−10/0 d) | 0,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 0,740 / mediana 0,740 / máx 0,740 TAO, coeficiente de variação 0,00. Rotação: 6 UIDs novos em 30 d, 0,50 de coldkeys já presentes (rotação de chaves).

**Código oficial (chronollm/sn38):** LLMs com corte temporal: gate de fuga (≥70% conhecido antes do corte, ≤10% depois); top 30 vão a duelos 1v1 julgados por GPT-5.4. **Top 10 com decaimento exponencial (#1 ~52%, #2 ~23%, #3 ~12%)**. Exige treinar um modelo (≤2,2B segundo o Discord).

**Atividade da equipa (30 d):** 2 commits, último 27/11. Sem issues abertas sobre scoring.

**Custos e líquido:** treino de LLM ≤2,2B: GPU UNKNOWN. Re-registo amortizado ≈ €0,0/mês. Líquido base / conservador / p25: n/d / n/d / n/d.

**Discord:** Avaliação em TEE, modelo ≤2,2B; COMMUNITY fala em self-mining (por verificar).

### SN25 UR — RED FLAG

**Veredicto:** Só 10% da alocação de miners vai para fornecedores no lançamento; newcomers ~€1/dia hoje; custo de IPs/banda desconhecido; COMMUNITY diz que os 2 maiores são do dono.

**Coortes (coldkeys novas):**

| Coorte | n | Sobrev. 3/7/15/30 d | €/dia mediana aos 3/7/15/30 d | Hoje: mediana / p25 / p75 | Média de vida: mediana / p25 / p75 | 1.º incentivo (mediana, d) | Nunca ganharam |
|---|---|---|---|---|---|---|---|
| ~30 d | 1 | 1,00/1,00/1,00/1,00 | €0,00/€0,00/€0,00/€0,00 | €0,00 / €0,00 / €0,00 | €0,00 / €0,00 / €0,00 | — | 1 |
| ~20 d | 10 | 1,00/1,00/1,00/— | €0,00/€21,20/€3,61/— | €1,12 / €0,36 / €1,18 | €8,96 / €2,25 / €9,37 | 3,90 | 2 |
| ~10 d | 2 | 1,00/1,00/—/— | €0,00/€1,98/—/— | €1,51 / €0,75 / €2,26 | €1,46 / €0,73 / €2,19 | 4,41 | 1 |

**Tendências (−30 / −20 / −10 / hoje):**

| Métrica | −30 d | −20 d | −10 d | hoje |
|---|---|---|---|---|
| Pago a miners (€/dia) | 172 | 115 | 154 | 146 |
| Registo (€) | 0,07 | 0,07 | 0,07 | 0,07 |
| Imunidade (dias) | 3,00 | 3,00 | 3,00 | 3,00 |
| top10 / top20 | 1,00 / 1,00 | 1,00 / 1,00 | 1,00 / 1,00 | 0,92 / 1,00 |
| ck1 / ck5 | 0,70 / 1,00 | 1,00 / 1,00 | 0,49 / 0,83 | 0,70 / 0,87 |
| Coldkeys / UIDs a ganhar | 2 / 2 | 1 / 1 | 8 / 8 | 20 / 21 |
| MinerBurned (−30/−20/−10/0 d) | 0,000 | 0,000 | 0,000 | 0,000 |

Registo em 30 d: mín 0,001 / mediana 0,001 / máx 0,001 TAO, coeficiente de variação 0,00. Rotação: 29 UIDs novos em 30 d, 0,10 de coldkeys já presentes (rotação de chaves).

**Código oficial (urfoundation/sn):** VPN descentralizada: fornecedores juntam-se a Node Operators; cauda de pools (1−θ) e cabeça de até 200 "fleets" (θ=0,3). No lançamento da mainnet só **10% da alocação de miners** ("momentum") vai para fornecedores; o resto para a reserva `ur-reserve`. NOs depositam α numa reserva imutável. Um UID isolado tem pouco a ganhar.

**Atividade da equipa (30 d):** 504 commits, último 07/12; 2 releases. Sem issues abertas sobre scoring.

**Custos e líquido:** IPs/largura de banda; custo UNKNOWN. Re-registo amortizado ≈ €0,0/mês. Líquido base / conservador / p25: n/d / n/d / n/d.

**Discord:** COMMUNITY: os 2 maiores miners são do dono (por verificar).

---

Dados derivados (sem endereços): `data/ranking_deep_2026-12-08_derived.json`. Fonte primária: chain (nó de arquivo) e repos oficiais. Nada aqui é conselho financeiro.
