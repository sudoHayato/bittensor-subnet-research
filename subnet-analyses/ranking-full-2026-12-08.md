# Ranking completo de mineração: todas as subnets da mainnet (dados de 2026-12-08, 05:33–05:45 Lisboa)

Pedido: correr a métrica de newcomer em todas as subnets (SN1–128; a chain tem hoje 135, as SN129–135 entram na tabela sem histórico) e alargar o filtro de hardware a GPUs baratas alugadas (~$0,2–0,5/h: RTX 3090/4090/A4000/A5000/L4; ~€150–360/mês). Continuam excluídos: H100/H200, multi-GPU, só Mac e só TDX.

## 0. Resumo

| # | Subnet | Registo | Hardware mínimo (oficial) | Infra €/mês | Ganho do newcomer mediano €/dia (média 8 d, mortos=0) / snapshot a ~15 d | Líquido €/mês (base / conservador) | Veredicto | Red flag principal |
|---|---|---|---|---|---|---|---|---|
| 1 | **SN50 Synth** | 0,0806 TAO / **€11,38** | CPU; sem mínimo no README (VPS pequeno) | ~€9 (Hetzner CX33) | **€7,12** / €3,93 | **≈ +€205 / +€109** (mês 1: menos €11 de registo) | **CONDICIONAL** (precisa de modelo com skill) | Paga crédito sobre o modelo da casa (72 h, floor 0): sem edge = 0; imunidade 9,1 d e quem tem peso 0 é desregistado; bugs de pontuação admitidos pela equipa; newcomers <10 d: mediana €0,05/dia |
| 2 | **SN92 REAX** | 0,5 TAO / **€70,57** | GPU NVIDIA ≥24 GB para s1-fast (RTX 3090/4090 medidas oficialmente); também há pools s1-lite (GPU ≥8 GB, 15%) e s1-cpu (≥4 cores/4 GB, 5%) | RTX 3090 RunPod community $0,22/h ≈ €148; RTX 4090 $0,34/h ≈ €229; 3090 secure $0,50/h ≈ €336 | **€23,96** (p25 €4,12) / €9,63 | 4090: ≈ +€474 / **+€44**; 3090 community: ≈ +€555 / +€125; p25 com 4090: −€121 | **CONDICIONAL** (GPU barata ok) | Não se sabe pela chain em que pool está cada miner (ganho por pool desconhecido); runtime tem de reproduzir o modelo de referência; "as regras mudam sem aviso" (Discord); commits quase diários |
| 3 | SN79 MVTRX | 0,0885 TAO / €12,49 | CPU 4 cores / 4 GB / 100 GB (min_compute.yml) | ~€9 (CX33) | €4,13 / **€0** (coorte de 6, 2 sobrevivem) | ≈ +€99 / **−€25** | **CONDICIONAL fraco** | Sobrevivência de coldkeys novas cai de 58% (~8 d) para 33% (~15 d, n=6); grupos de rotação têm ~2/3 da paga |
| 4 | SN31 rec4ll (Recall) | 0,99 TAO / **€139,73** | CPU 8 vCPU / 32 GB / 200 GB SSD (min_compute.yml); GPU opcional | ~€30 (CX53) | €6,95 / **€0** | ≈ +€12 / negativo | **RED FLAG** | Todos os 250 UIDs recebem o mesmo (€6,9/dia): é o modo "equal split" do validador quando nenhum miner ganha unidades, logo paga-se pelo registo, não pelo serviço. 243 coldkeys novas há ~15 d, só 39% continuam. Registo de €140 demora ~20 d a recuperar. Equipa planeia TDX |
| 5 | SN24 ms.computer | 0,1 TAO / €14,11 | Linux, Docker, IPv4 estático, root; típico 4 vCPU / 16 GB | ~€16,5 (CX43) | €2,08 / €0 | ≈ +€32 / negativo | **RED FLAG** | Paga pouco (€2/dia), 50% das coldkeys novas saem em ~15 d; pagamento opaco por qualificação (queixas no Discord) |

Fora do filtro de hardware ou com custos que matam a margem (passaram nos filtros da chain): SN28 SayGM (Phala TDX obrigatório + chaves de API próprias), SN19 Blockmachine (nós archive/RPC, 90% para os 5 maiores por chain), SN32 ItsAI (bundle corre em H100 80 GB; avaliação paga $100–150), SN13 Data Universe (€1,68/dia antes dos custos de scraping; RED FLAG já conhecido).

**Conclusão honesta:** alargar a análise a todas as subnets e a GPUs baratas acrescenta **uma** candidata nova com números positivos (SN92 REAX com RTX 3090/4090) e reabilita a **SN50 Synth** (a coorte de ~15 d sobreviveu toda). Nenhuma é "fácil": a SN50 exige um modelo melhor que o da casa e a SN92 exige reproduzir um modelo de referência numa GPU alugada, com ganho por pool por confirmar. A SN79 piora quando se olha a 15 dias.

### Quantas subnets passam cada filtro

| Filtro | SN1–128 | Todas (135) |
|---|---|---|
| Analisadas | 128 | 135 |
| F1: pagam ≥ €50/dia a miners que não são do dono (incentivo, fora MinerBurned/dono) | 78 | 80 |
| F2: coldkeys novas (<10 d, n≥3) com mediana > €0/dia | 21 | 21 |
| F3: coorte de coldkeys novas de há ~8,4 d (n≥3) com sobrevivência ≥50% e mediana (mortos=0) > €0 | 9 | 9 |
| F4: hardware dentro do filtro alargado (CPU/VPS ou 1 GPU barata; sem H100, multi-GPU, Mac, só-TDX) | 6 (SN13, 24, 31, 50, 79, 92) | 6 |
| F5: sobrevivência a ~15 d ≥50% e mediana (mortos=0) > €0 | 2 (SN50, SN92) | 2 |
| F6: líquido positivo no caso conservador | 2 (SN50; SN92 só com a média, o p25 é negativo) | 2 |

---

## 1. Método

- **Fonte:** chain (SDK bittensor 10.5.0). `get_all_metagraphs_info` no finney ao bloco 9 675 313 (2026-12-08 ~05:33 Lisboa), mais `MinerBurned`, `Burn`, `SubnetOwner`, `SubnetOwnerHotkey`, `MechanismEmissionSplit` por subnet. Snapshots antigos do nó de arquivo (−4,4 d, −8,4 d, −15,4 d) e amostras diárias de 8 dias para as candidatas. Não foi preciso usar a API Taostats (a chain bastou).
- **Preço:** TAO = €141,14 / $153,33 (CoinGecko, 2026-12-08 05:32 Lisboa). Ganhos em alpha convertidos com o moving price de cada subnet. Bruto: sem slippage alpha→TAO.
- **Só o vetor de incentivo** (o campo `emission` inclui dividendos de validadores). Fator alpha por unidade de incentivo calibrado por subnet a partir de UIDs só com incentivo; em 19 subnets sem UIDs desse tipo usa-se `(tempo+1) × alpha_out_emission × 0,41`.
- **Pago a miners** = incentivo em UIDs sem validator permit, excluindo a coldkey e a hotkey do dono. `MinerBurned` vem da chain.
- **Coldkey nova** = coldkey ausente do snapshot de −15,4 d. **Ck novas <10 d** = coldkeys novas cujo UID mais antigo tem <10 d; ganho somado por coldkey.
- **Coorte −8 d** = coldkeys novas com um UID de miner de <7 d no snapshot de −8,4 d. Sobrevivência = a coldkey ainda tem um UID de miner hoje. Mediana com os desregistados a €0.
- **Média 8 d** (candidatas): 9 amostras diárias do nó de arquivo; média por coldkey da coorte −8 d, com €0 depois do desregisto; preço do alpha e fator atuais em todas as amostras.
- **Sobrevivência ~15 d** (5 candidatas): coorte = coldkeys novas (ausentes a −22 d) com UID <7 d no snapshot de −15,4 d.
- **Líquido mensal** = ganho × 30 − infraestrutura − registo × taxa de re-registo (1 − sobrevivência a 15 d) / 15,4 × 30. Base = média 8 d; conservador = snapshot da coorte de ~15 d. Mês 1: tirar ainda o primeiro registo. Preços de infraestrutura sem IVA.
- **Infraestrutura:** Hetzner CX33 4 vCPU/8 GB €8,49 + IPv4 €0,50; CX43 8 vCPU/16 GB €15,99 + €0,50; CX53 16 vCPU/32 GB/320 GB €29,49 + €0,50 (preços desde 15/06/2026; stock limitado). RunPod (página de preços, 08/12): RTX 3090 community $0,22/h, secure $0,50/h; RTX 4090 desde $0,34/h; RTX A5000 community $0,16/h. 730 h/mês; $1 ≈ €0,92. Disco e portas abertas dos pods podem custar extra.

**Limitações:** amostras pequenas nas coortes (SN92 n=11/17, SN50 n=22/11, SN79 n=12/6). Uma coldkey nova pode ser um operador antigo com carteira nova. Os ganhos são de pesos; mudanças de regras (frequentes) podem alterar tudo. Custos de APIs/LLM não são observáveis on-chain.

---

## 2. Mudanças desde o ranking de 2026-12-08 (dados de 07/12 à noite)

- **SN46 Instant:** `MinerBurned` = 0,997. O pagamento a miners caiu para **~€2,6/dia** (ontem €861/dia). O regime de pagamento continua instável: passa a RED FLAG enquanto não estabilizar.
- **SN76 Ormas:** `MinerBurned` 0,949 (ontem 0,930), €49/dia pagos.
- **SN121 sundae_bar:** 50% queimado, um só miner a ganhar (sem alteração).
- **SN12 Horde:** 99,4% queimado (sem alteração).

---

## 3. Candidatas em detalhe

### 3.1 SN50 Synth: CONDICIONAL (nº 1)
- **Links:** https://github.com/mode-network/synth-subnet · https://synthdata.co · https://taostats.io/subnets/50
- **Chain:** registo €11,38; imunidade 9,1 d; €2 625/dia pagos a miners; top10 = 74%; maior coldkey 23%. Ck novas <10 d: 41, mediana **€0,05/dia** (os mais novos ainda não ganham). Coorte −8 d: 22, sobrevivência 100% (dentro da imunidade), mediana hoje €2,57, **média 8 d €7,12** (p25 €0,88). Coorte ~15 d: 11, **sobrevivência 100%**, mediana €3,93.
- **Hardware (oficial):** modelo em CPU (simulação de trajetórias de preço), porta 8091, backtester `synth-lib`; o README não fixa mínimo.
- **Discord [TEAM]:** bugs de pontuação confirmados; a V1 paga o crédito sobre o modelo da casa nas últimas 72 h, com floor 0 (o rank não conta). **[COMMUNITY]:** ~18 keys novas/dia; quem tem peso 0 numa epoch é desregistado; 85 de 124 keys ativas tiveram peso 0 pelo menos uma vez desde 04/12.
- **Moat:** não é de dados; é de **skill do modelo**. Sem modelo melhor que o da casa, o ganho é 0 e vem o desregisto.
- **Líquido:** base ≈ +€205/mês; conservador ≈ +€109/mês; a VPS é €9. Para quem só corre o modelo de exemplo, o mais provável é perto de €0.
- **Veredicto:** CONDICIONAL. É a melhor relação custo/risco (registo €11, CPU), mas só com um modelo testado no backtester antes de registar.

### 3.2 SN92 REAX: CONDICIONAL (nº 2; entra pelo filtro de GPU barata)
- **Links:** https://github.com/reaxlabs/reax-subnet · https://reax.co · https://taostats.io/subnets/92
- **Chain:** registo €70,57; imunidade 1 d; €7 232/dia pagos; top10 = 52%; maior coldkey 23%. Ck novas <10 d: 18, mediana €10,46. Coorte −8 d: 11, sobrevivência 100%, **média 8 d €23,96** (p25 €4,12). Coorte ~15 d: 17, **sobrevivência 88%**, mediana €9,63. O cluster mais comum de UIDs ganha €9,6/dia (54 UIDs).
- **Hardware (oficial, docs/hardware.md, docs/DESIGN-POOLS.md):** s1-fast = 1 GPU NVIDIA ≥24 GB (RTX 3090, 4090, 5090, A6000, L40S medidas); s1-pro = classe 48–96 GB (fora do filtro). Tier GPU 80% (s1-fast 35 / s1-pro 65), s1-lite (GPU ≥8 GB GGUF, 15%), s1-cpu (≥4 cores / 4 GB, 5%; a média por miner de um tier é no máximo metade da do tier acima). O runtime tem de reproduzir a referência (self-check antes de registar).
- **Discord:** "as regras mudam sem aviso; TEE opcional".
- **Custos:** RTX 3090 community ~€148/mês, 4090 ~€229/mês, sem APIs pagas.
- **Líquido:** com 4090, base ≈ +€474 e conservador ≈ +€44 (p25 −€121); com 3090 community, ≈ +€125 no conservador.
- **Veredicto:** CONDICIONAL. Os dados da chain são os melhores do lote para newcomers (88% vivos a ~15 d), mas o ganho por pool não se vê on-chain e o caso conservador anda perto de zero com GPU alugada. Antes de registar convém confirmar no dashboard ou com a equipa quanto ganha um s1-fast típico.

### 3.3 SN79 MVTRX: CONDICIONAL fraco (nº 3)
- **Links:** https://github.com/taos-im/sn-79 · https://mvtrx.ai · https://taostats.io/subnets/79
- Registo €12,49; CPU 4c/4 GB/100 GB; VPS €9. Ck novas <10 d: 33, mediana €6,30. Coorte −8 d: 12, 58% vivos, média 8 d €4,13. **Coorte ~15 d: 6, só 2 vivos (33%), mediana €0.**
- Líquido: base ≈ +€99; conservador ≈ −€25. Rotação de keys pelos grupos (TEAM: ~2/3 dos slots e da paga).
- Veredicto: CONDICIONAL fraco; a imagem a 15 dias é pior que a de ontem (amostra pequena).

### 3.4 SN31 rec4ll / Recall: RED FLAG
- **Links:** https://github.com/rec4ll-main/recall-miner · https://rec4ll.com · https://taostats.io/subnets/31
- Registo **€139,73** (min_burn subido para 0,99 TAO "temporariamente", TEAM 03/12). Hardware: 8 vCPU / 32 GB / 200 GB SSD; GPU opcional; uma hotkey por coldkey.
- Os 250 UIDs ganham **todos €6,85–6,9/dia**. A doc do validador (`docs/MASTER.md`) diz que, "if no miner earns units, all 100 units are split equally across every miner": a paga atual não depende do serviço.
- Coorte −8 d: 142 coldkeys novas, 87% vivas. **Coorte ~15 d: 243 coldkeys novas, 39% vivas, mediana €0.** Há fortes sinais de farm de registos.
- Líquido: base ≈ +€12/mês; conservador negativo. RED FLAG: o registo de €140 só se paga em ~20 dias e a maioria não chega lá; quando a pontuação real entrar, a paga muda.

### 3.5 SN24 ms.computer: RED FLAG para orçamento pequeno
- **Links:** https://github.com/misscomputer/mscomputer-miner · https://ms.computer
- Registo €14,11; 4 vCPU/16 GB típico, IPv4 estático, root; mediana €2,08/dia (média 8 d); a ~15 d, 50% das coldkeys novas saíram (mediana €0). Pagamento opaco por qualificação (COMMUNITY). Líquido ≈ +€32 / negativo.

### 3.6 Passaram na chain, mas falham hardware ou custos
- **SN28 SayGM** (https://github.com/taostat/gm-miner): média 8 d €49,5, mas o deploy é Phala TDX (só-TDX, excluído) e o miner paga capacidade de APIs upstream (Anthropic/OpenAI…). Margem não verificável.
- **SN19 Blockmachine** (https://github.com/taostat/blockmachine-miner): nós RPC/archive próprios; 90% de cada chain vai para os 5 UIDs archive com mais CU e 10% para 10 full nodes; 211 de 241 miners a €0. Hardware de archive pesado; winner-heavy.
- **SN32 ItsAI** (https://github.com/It-s-AI/llm-detection): o bundle corre numa H100 80 GB; cada avaliação custa $100–150 (Discord); rei leva 85%.
- **SN13 Data Universe:** €1,68/dia antes de scraping (Apify etc.); RED FLAG mantido.
- Quase passaram: SN5 Hone (sobrevivência 29% a ~8 d), SN22 Desearch e SN41 Almanac (coorte de 1–2), SN107 Minos (mediana da coorte €0), SN46 (pagamento a miners quase todo queimado hoje).

---

## 4. Tabela completa (todas as subnets)

Colunas: registo; `MinerBurned`; quota do incentivo dos miners no dono; pago a miners não-dono; miners a ganhar; top10 e maior coldkey (quotas do incentivo pago); coldkeys novas <10 d; coorte de −8,4 d. Filtro = último filtro de chain passado (F1–F3). "sem histórico" = subnet ausente do snapshot de −15 d.

| SN | Nome | Registo € | MinerBurned | Dono % | Pago a miners €/dia | Miners a ganhar | Top10 | Maior ck | Ck novas <10 d: n / mediana €/dia | Coorte −8 d: n / sobrev. / mediana €/dia (mortos=0) | Filtro |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Apex | 0,07 | 54% | 0% | 977,1 | 3 | 100% | 42% | 19 / 0,00 | 6 / 100% / 0,00 | F1 |
| 2 | DaniLabs | 0,07 | 82% | 0% | 205,8 | 17 | 60% | 90% | 6 / 0,00 | 17 / 100% / 0,00 | F1 |
| 3 | Teutonic | 143,22 | 0% | 0% | 6348,2 | 4 | 100% | 80% | 0 / – | 0 / – / – | F1 |
| 4 | Targon | 0,07 | 0% | 0% | 15781,4 | 1 | 100% | 100% | 3 / 0,00 | 0 / – / – | F1 |
| 5 | Hone | 18,89 | 0% | 0% | 4945,4 | 239 | 7% | 16% | 22 / 11,30 | 14 / 29% / 0,00 | F2 |
| 6 | Numinous | 28,23 | 0% | 0% | 323,1 | 147 | 64% | 34% | 5 / 0,00 | 4 / 100% / 0,00 | F1 |
| 7 | Tensorader | 28,23 | 0% | 0% | 1456,3 | 21 | 57% | 7% | 225 / 0,00 | 64 / 17% / 0,00 | F1 |
| 8 | Vanta | 0,07 | 0% | 0% | 2850,5 | 19 | 100% | 97% | 13 / 0,00 | 3 / 100% / 0,00 | F1 |
| 9 | iota | 0,07 | 0% | 0% | 4977,3 | 1 | 100% | 100% | 9 / 0,00 | 2 / 100% / 0,00 | F1 |
| 10 | Pareton | 0,07 | 100% | – | 0,0 | 0 | – | – | 1 / 0,00 | 2 / 100% / 0,00 | – |
| 11 | TrajectoryRL | 2,82 | 0% | 0% | 3496,5 | 9 | 100% | 32% | 18 / 0,00 | 0 / – / – | F1 |
| 12 | Horde | 0,07 | 99% | 100% | 3,9 | 1 | 100% | 100% | 4 / 0,00 | 9 / 100% / 0,00 | – |
| 13 | Data Universe | 0,22 | 71% | 0% | 420,0 | 234 | 5% | 4% | 39 / 2,03 | 23 / 61% / 2,03 | F3 |
| 14 | Cacheon | 0,07 | 0% | 0% | 3006,2 | 4 | 100% | 32% | 4 / 0,00 | 5 / 100% / 0,00 | F1 |
| 15 | ORO | 14,11 | 0% | 0% | 5657,7 | 54 | 98% | 97% | 50 / 0,00 | 35 / 60% / 0,00 | F1 |
| 16 | bitads | 141,14 | 0% | – | 0,0 | 0 | – | – | 0 / – | 0 / – / – | – |
| 17 | 404—GEN | 0,07 | 0% | – | 0,0 | 0 | – | – | 3 / 0,00 | 4 / 100% / 0,00 | – |
| 18 | Zeus | 141,14 | 0% | 0% | 1096,5 | 32 | 98% | 56% | 0 / – | 3 / 100% / 0,55 | F1 |
| 19 | blockmachine | 141,14 | 0% | 0% | 2993,5 | 30 | 89% | 22% | 3 / 24,40 | 7 / 100% / 18,10 | F3 |
| 20 | Witness | 28,23 | 0% | – | 0,0 | 0 | – | – | 0 / – | 0 / – / – | – |
| 21 | AdTAO | 14,11 | 0% | – | 0,0 | 0 | – | – | 4 / 0,00 | 7 / 100% / 0,00 | – |
| 22 | Desearch | 0,13 | 30% | 0% | 745,1 | 239 | 5% | 18% | 8 / 24,07 | 1 / 100% / 14,99 | F2 |
| 23 | Trishool | 14,11 | 100% | 100% | 0,0 | 0 | – | – | 0 / – | 0 / – / – | – |
| 24 | ms.computer | 14,11 | 0% | 0% | 3592,0 | 802 | 3% | 10% | 42 / 5,04 | 49 / 76% / 2,21 | F3 |
| 25 | UR | 0,07 | 0% | 0% | 146,1 | 21 | 92% | 70% | 8 / 0,00 | 2 / 100% / 1,51 | F1 |
| 26 | Pocket | 141,14 | 0% | – | 0,0 | 0 | – | – | 2 / 0,00 | 3 / 100% / 0,00 | – |
| 27 | Komms | 0,07 | 100% | – | 0,0 | 0 | – | – | 36 / 0,00 | 36 / 86% / 0,00 | – |
| 28 | SayGM | 27,85 | 0% | 0% | 6132,6 | 124 | 40% | 11% | 29 / 8,31 | 22 / 100% / 1,94 | F3 |
| 29 | hoτfloaτ | 0,07 | 0% | – | 0,0 | 0 | – | – | 2 / 0,00 | 1 / 100% / 0,00 | – |
| 30 | Endure Network | 35,28 | 98% | 0% | 23,9 | 41 | 33% | 40% | 2 / 0,00 | 0 / – / – | – |
| 31 | rec4ll | 139,73 | 0% | 0% | 1712,5 | 250 | 4% | 0% | 95 / 6,85 | 142 / 87% / 6,85 | F3 |
| 32 | ItsAI | 4,94 | 0% | 0% | 586,2 | 241 | 5% | 25% | 3 / 29,29 | 3 / 100% / 29,29 | F3 |
| 33 | SN33 | 10,36 | 25% | 0% | 1145,1 | 246 | 6% | 14% | 2 / 83,08 | 8 / 0% / 0,00 | F1 |
| 34 | Yugos | 70,57 | 0% | 0% | 4279,4 | 2 | 100% | 90% | 4 / 0,00 | 2 / 100% / 0,00 | F1 |
| 35 | TTedu | 14,11 | 0% | 0% | 4038,1 | 2 | 100% | 81% | 28 / 0,00 | 31 / 100% / 0,00 | F1 |
| 36 | Weir | 42,34 | 0% | – | 0,0 | 0 | – | – | 0 / – | 0 / – / – | – |
| 37 | Aurelius | 0,07 | 86% | 86% | 141,4 | 1 | 100% | 100% | 1 / 0,00 | 2 / 100% / 0,00 | F1 |
| 38 | ChronoLLM | 104,44 | 0% | 0% | 379,9 | 5 | 100% | 50% | 1 / 0,00 | 2 / 100% / 7,56 | F1 |
| 39 | Kokoah | 0,07 | 0% | 0% | 2545,6 | 9 | 100% | 37% | 10 / 0,07 | 8 / 100% / 0,00 | F2 |
| 40 | Ralph | 139,73 | 0% | – | 0,0 | 0 | – | – | 0 / – | 0 / – / – | – |
| 41 | Almanac | 14,11 | 0% | 0% | 2784,0 | 154 | 70% | 11% | 7 / 162,43 | 2 / 100% / 6,11 | F2 |
| 42 | CADmind | 0,07 | 0% | 0% | 742,1 | 8 | 100% | 16% | 44 / 0,00 | 10 / 100% / 0,00 | F1 |
| 43 | Graphite | 14,11 | 79% | 100% | 0,0 | 0 | – | – | 0 / – | 0 / – / – | – |
| 44 | Score | 7,54 | 0% | – | 0,0 | 0 | – | – | 58 / 0,00 | 25 / 48% / 0,00 | – |
| 45 | AlphaRidge.ai | 0,07 | 36% | 0% | 453,4 | 225 | 43% | 17% | 72 / 0,15 | 12 / 42% / 0,00 | F2 |
| 46 | Instant | 14,11 | 100% | 0% | 2,6 | 6 | 100% | 26% | 3 / 0,30 | 3 / 100% / 0,00 | – |
| 47 | Optia | 14,11 | 100% | – | 0,0 | 0 | – | – | 2 / 0,00 | 0 / – / – | – |
| 48 | Quantum Compute | 0,07 | 0% | – | 0,0 | 0 | – | – | 0 / – | 3 / 100% / 0,00 | – |
| 49 | Nepher Robotics | 7,06 | 98% | 0% | 5,3 | 1 | 100% | 100% | 2 / 2,63 | 3 / 100% / 0,00 | – |
| 50 | Synth | 11,38 | 0% | 0% | 2625,3 | 123 | 74% | 23% | 41 / 0,05 | 22 / 100% / 2,57 | F3 |
| 51 | lium.io | 70,57 | 0% | 0% | 10105,9 | 69 | 74% | 19% | 4 / 1,12 | 4 / 100% / 0,00 | F2 |
| 52 | Dojo | 141,14 | 100% | – | 0,0 | 0 | – | – | 0 / – | 0 / – / – | – |
| 53 | engy | 0,07 | 0% | 0% | 7682,9 | 7 | 100% | 40% | 3 / 0,00 | 1 / 100% / 0,00 | F1 |
| 54 | Yanez | 0,07 | 0% | 0% | 81,0 | 84 | 19% | 35% | 2 / 1,43 | 3 / 100% / 0,00 | F1 |
| 55 | NIOME | 0,07 | 0% | – | 0,0 | 0 | – | – | 22 / 0,00 | 15 / 40% / 0,00 | – |
| 56 | Gradients | 0,07 | 0% | 0% | 5561,5 | 8 | 100% | 37% | 15 / 0,00 | 10 / 100% / 0,00 | F1 |
| 57 | Roa | 139,73 | 100% | 100% | 0,0 | 0 | – | – | 1 / 0,00 | 1 / 100% / 0,00 | – |
| 58 | Attune | 9,97 | 0% | 0% | 3529,9 | 66 | 31% | 8% | 30 / 0,00 | 13 / 100% / 0,00 | F1 |
| 59 | agent-arena | 0,07 | 0% | 0% | 1335,7 | 1 | 100% | 100% | 19 / 0,00 | 7 / 100% / 0,00 | F1 |
| 60 | Bitsec.ai | 0,07 | 50% | 0% | 98,4 | 1 | 100% | 100% | 4 / 0,00 | 4 / 100% / 0,00 | F1 |
| 61 | RedTeam | 34,86 | 0% | 0% | 1767,1 | 91 | 13% | 1% | 174 / 0,00 | 141 / 28% / 0,00 | F1 |
| 62 | Ridges | 0,07 | 0% | 0% | 2182,6 | 40 | 63% | 9% | 13 / 0,00 | 30 / 100% / 0,00 | F1 |
| 63 | Enigma | 0,07 | 0% | 0% | 1368,4 | 10 | 100% | 100% | 2 / 0,00 | 1 / 100% / 0,00 | F1 |
| 64 | Chutes | 0,07 | 0% | 0% | 14546,5 | 8 | 100% | 34% | 2 / 0,00 | 1 / 100% / 0,00 | F1 |
| 65 | True Performance N | 28,23 | 65% | 0% | 226,3 | 1 | 100% | 100% | 5 / 0,00 | 3 / 100% / 0,00 | F1 |
| 66 | conjectures | 0,07 | 0% | 0% | 752,8 | 1 | 100% | 100% | 1 / 0,00 | 2 / 100% / 0,00 | F1 |
| 67 | Harnyx | 0,07 | 0% | 0% | 875,3 | 142 | 55% | 34% | 15 / 0,64 | 14 / 7% / 0,00 | F2 |
| 68 | NOVA | 7,70 | 0% | 0% | 2880,3 | 1 | 100% | 100% | 1 / 0,00 | 2 / 0% / 0,00 | F1 |
| 69 | Herald | 0,07 | 100% | – | 0,0 | 0 | – | – | 1 / 0,00 | 2 / 100% / 0,00 | – |
| 70 | Fugal | 0,07 | 79% | 0% | 89,9 | 1 | 100% | 100% | 5 / 0,00 | 19 / 68% / 0,00 | F1 |
| 71 | Leadpoet | 0,07 | 22% | 0% | 702,9 | 1 | 100% | 100% | 4 / 0,00 | 2 / 100% / 0,00 | F1 |
| 72 | coldev | 0,07 | 100% | – | 0,0 | 0 | – | – | 57 / 0,00 | 2 / 100% / 0,00 | – |
| 73 | Elenost | 70,57 | 0% | – | 0,0 | 0 | – | – | 0 / – | 0 / – / – | – |
| 74 | Gittensor | 21,17 | 100% | – | 0,0 | 0 | – | – | 0 / – | 0 / – / – | – |
| 75 | Hippius | 141,14 | 0% | 0% | 6939,2 | 64 | 100% | 100% | 0 / – | 0 / – / – | F1 |
| 76 | Ormas | 0,07 | 95% | 0% | 49,4 | 4 | 100% | 49% | 9 / 0,00 | 4 / 100% / 0,00 | – |
| 77 | Liquidity | 0,07 | 0% | 0% | 1078,3 | 8 | 100% | 38% | 1 / 0,00 | 2 / 100% / 0,00 | F1 |
| 78 | Sentinel | 70,57 | 100% | – | 0,0 | 0 | – | – | 13 / 0,00 | 7 / 100% / 0,00 | – |
| 79 | MVTRX | 12,49 | 0% | 0% | 1144,5 | 247 | 10% | 21% | 33 / 6,30 | 12 / 58% / 2,75 | F3 |
| 80 | OpenRoboto | 0,07 | 0% | 0% | 1278,4 | 16 | 92% | 54% | 12 / 0,00 | 1 / 100% / 0,00 | F1 |
| 81 | Reliquary | 0,07 | 0% | 0% | 163,4 | 74 | 60% | 28% | 18 / 0,06 | 4 / 100% / 0,00 | F2 |
| 82 | Noah | 494,66 | 98% | 0% | 112,1 | 79 | 18% | 45% | 2 / 0,50 | 3 / 100% / 0,36 | F1 |
| 83 | CliqueAI | 14,11 | 0% | 0% | 2428,6 | 234 | 13% | 27% | 11 / 0,00 | 7 / 71% / 0,00 | F1 |
| 84 | Soren | 141,14 | 0% | 0% | 74,8 | 4 | 100% | 64% | 28 / 0,00 | 14 / 64% / 0,00 | F1 |
| 85 | Vidaio | 0,07 | 0% | 0% | 38,5 | 2 | 100% | 67% | 4 / 0,00 | 4 / 100% / 0,00 | – |
| 86 | OnSale | 14,11 | 0% | – | 0,0 | 0 | – | – | 0 / – | 0 / – / – | – |
| 87 | Provenonce | 0,14 | 100% | – | 0,0 | 0 | – | – | 2 / 0,00 | 0 / – / – | – |
| 88 | Investing | 1,41 | 0% | 0% | 675,7 | 61 | 57% | 10% | 13 / 0,00 | 28 / 100% / 0,21 | F1 |
| 89 | InfiniteQuant | 3,53 | 0% | 0% | 194,1 | 36 | 49% | 14% | 64 / 0,00 | 49 / 100% / 0,00 | F1 |
| 90 | KubeTEE | 0,07 | 20% | 0% | 1077,4 | 1 | 100% | 100% | 1 / 0,00 | 3 / 100% / 0,00 | F1 |
| 91 | cascade | 14,11 | 100% | – | 0,0 | 0 | – | – | 10 / 0,00 | 3 / 100% / 0,00 | – |
| 92 | REAX | 70,57 | 0% | 0% | 7231,8 | 230 | 52% | 23% | 18 / 10,46 | 11 / 100% / 19,26 | F3 |
| 93 | Bitcast | 0,71 | 2% | – | 0,0 | 0 | – | – | 1 / 0,00 | 0 / – / – | – |
| 94 | Cathedral | 0,07 | 90% | – | 0,0 | 0 | – | – | 2 / 0,00 | 1 / 100% / 0,00 | – |
| 95 | Actual | 0,07 | 100% | – | 0,0 | 0 | – | – | 2 / 0,00 | 2 / 100% / 0,00 | – |
| 96 | Verathos | 14,11 | 70% | 0% | 247,4 | 12 | 99% | 48% | 0 / – | 0 / – / – | F1 |
| 97 | Ingot | 12,03 | 33% | 0% | 2185,4 | 2 | 100% | 50% | 13 / 0,00 | 10 / 100% / 0,00 | F1 |
| 98 | NeverPlayAlone | 7,06 | 0% | – | 0,0 | 0 | – | – | 1 / 0,00 | 3 / 100% / 0,00 | – |
| 99 | Axonry | 70,57 | 0% | – | 0,0 | 0 | – | – | 4 / 0,00 | 8 / 100% / 0,00 | – |
| 100 | Cortex | 0,07 | 100% | – | 0,0 | 0 | – | – | 1 / 0,00 | 2 / 100% / 0,00 | – |
| 101 | Tag101 | 2,89 | 0% | 0% | 1184,1 | 242 | 5% | 52% | 6 / 1,96 | 2 / 0% / 0,00 | F2 |
| 102 | ConnitoAI | 1,09 | 100% | – | 0,0 | 0 | – | – | 7 / 0,00 | 8 / 25% / 0,00 | – |
| 103 | Terza Inference | 0,07 | 0% | – | 0,0 | 0 | – | – | 2 / 0,00 | 1 / 100% / 0,00 | – |
| 104 | TAOstatus | 70,57 | 0% | – | 0,0 | 0 | – | – | 0 / – | 0 / – / – | – |
| 105 | Beam | 0,25 | 0% | 0% | 1448,0 | 179 | 25% | 40% | 28 / 0,00 | 31 / 45% / 0,00 | F1 |
| 106 | Nodexo | 0,07 | 0% | 0% | 274,3 | 7 | 100% | 35% | 3 / 9,89 | 1 / 100% / 0,00 | F2 |
| 107 | Minos | 139,73 | 0% | 0% | 6750,8 | 20 | 94% | 80% | 11 / 23,39 | 6 / 83% / 0,00 | F2 |
| 108 | ChipForge | 7,06 | 80% | 0% | 179,0 | 2 | 100% | 74% | 4 / 0,00 | 1 / 100% / 0,00 | F1 |
| 109 | armeni | 0,10 | 0% | – | 0,0 | 0 | – | – | 65 / 0,00 | 30 / 20% / 0,00 | – |
| 110 | Green Compute | 0,07 | 0% | 0% | 968,2 | 3 | 100% | 54% | 7 / 0,00 | 1 / 100% / 0,00 | F1 |
| 111 | Claims | 7,06 | 38% | 0% | 765,7 | 3 | 100% | 70% | 16 / 0,00 | 4 / 100% / 0,00 | F1 |
| 112 | THOR | 139,73 | 0% | – | 0,0 | 0 | – | – | 0 / – | 0 / – / – | – |
| 113 | Elo | 141,14 | 0% | – | 0,0 | 0 | – | – | 11 / 0,00 | 9 / 100% / 0,00 | – |
| 114 | bitts.io | 70,57 | 0% | 0% | 539,7 | 64 | 99% | 99% | 4 / 0,08 | 13 / 100% / 0,00 | F2 |
| 115 | MoirAI | 0,07 | 100% | – | 0,0 | 0 | – | – | 2 / 0,00 | 1 / 100% / 0,00 | – |
| 116 | Carbon | 0,07 | 0% | 0% | 7105,0 | 4 | 100% | 50% | 72 / 0,00 | 95 / 59% / 0,00 | F1 |
| 117 | everyframe.studio | 7,06 | 0% | 0% | 1458,9 | 17 | 100% | 39% | 1 / 0,00 | 4 / 100% / 30,79 | F1 |
| 118 | Ditto | 0,07 | 70% | 0% | 275,9 | 5 | 100% | 40% | 17 / 0,00 | 18 / 94% / 0,00 | F1 |
| 119 | CapabilityForge Ne | 0,07 | 100% | – | 0,0 | 0 | – | – | 1 / 0,00 | 2 / 100% / 0,00 | – |
| 120 | Affine | 49,94 | 10% | 0% | 14517,0 | 2 | 100% | 50% | 18 / 0,00 | 7 / 43% / 0,00 | F1 |
| 121 | sundae_bar | 0,07 | 50% | 0% | 640,0 | 1 | 100% | 100% | 13 / 0,00 | 29 / 100% / 0,00 | F1 |
| 122 | CookingTAO | 0,07 | 10% | – | 0,0 | 0 | – | – | 0 / – | 3 / 100% / 0,00 | – |
| 123 | MANTIS | 21,17 | 54% | 0% | 292,1 | 235 | 29% | 20% | 1 / 0,05 | 2 / 50% / 0,01 | F1 |
| 124 | Swarm | 70,57 | 0% | 0% | 1932,6 | 12 | 96% | 59% | 9 / 0,00 | 7 / 100% / 0,00 | F1 |
| 125 | Refinery | 0,07 | 93% | 0% | 47,9 | 3 | 100% | 69% | 1 / 0,00 | 1 / 100% / 0,00 | – |
| 126 | Attelier | 28,23 | 100% | – | 0,0 | 0 | – | – | 0 / – | 0 / – / – | – |
| 127 | Zils | 0,07 | 84% | 0% | 145,8 | 6 | 100% | 70% | 12 / 0,00 | 13 / 100% / 0,00 | F1 |
| 128 | ByteLeap | 0,07 | 0% | – | 0,0 | 0 | – | – | 2 / 0,00 | 1 / 100% / 0,00 | – |
| 129 | Microtensor | 1,41 | 0% | 0% | 283,9 | 3 | 100% | 50% | sem histórico | sem histórico | F1 |
| 130 | sha | 0,08 | 100% | – | 0,0 | 0 | – | – | sem histórico | sem histórico | – |
| 131 | Unidroid | 141,14 | 29% | 0% | 11,3 | 1 | 100% | 100% | sem histórico | sem histórico | – |
| 132 | kitani | 0,71 | 26% | 0% | 1696,6 | 33 | 75% | 16% | sem histórico | sem histórico | F1 |
| 133 | signet | 141,14 | 0% | – | 0,0 | 0 | – | – | sem histórico | sem histórico | – |
| 134 | glagolitic_az | 0,47 | 0% | – | 0,0 | 0 | – | – | sem histórico | sem histórico | – |
| 135 | Layer 1 | 141,14 | 0% | 0% | 4,6 | 1 | 100% | 100% | sem histórico | sem histórico | – |

---
Dados derivados (agregados, sem endereços): [`data/ranking_full_2026-12-08_derived.json`](../data/ranking_full_2026-12-08_derived.json). Notas do Discord: [discord-notes/notes.md](../discord-notes/notes.md). Ranking anterior (7 candidatas): [ranking-2026-12-08.md](ranking-2026-12-08.md). Ganhos brutos. Não é aconselhamento financeiro.
