# Discord Bittensor: base de conhecimento (read-only)
Legenda: [TEAM] = cargo oficial / dono da subnet / Opentensor; [COMMUNITY] = membro sem cargo oficial (handles de membros da comunidade omitidos). Só é dado como certo o que foi confirmado em fonte oficial.

Acesso: só leitura. Nada foi escrito, reagido ou alterado no servidor.

Inventário de canais: [discord-inventory-2026-12-07.txt](discord-inventory-2026-12-07.txt).

## Lote 1: lido a 2026-12-07 ~22:35 (Lisboa)
Nota: numa primeira passagem nem todos os canais de subnets estavam visíveis na barra lateral (as definições de "Canais & Cargos" controlam que canais aparecem); depois todos ficaram visíveis, ver o inventário.

### #announce (https://discord.com/channels/799672011265015819/830075335084474390), 01/10 a 05/12/2026
- [TEAM] 13/10, consτ: o lock cost de uma subnet nova passa a cair para metade a cada 8 dias (antes 16), a imunidade de subnet nova passa a 60 dias (antes 120), e o intervalo mínimo de 2 dias entre registos mantém-se. "Make sure your emissions are not the lowest on the network." Consulta: `btcli subnet list` e `btcli subnet lock-cost`.
- [TEAM] 19/10, consτ: a mainnet v481 traz o eTAO (expressive TAO). O dono da subnet escolhe a divisão da emissão entre dono, validadores e mineiros (`btcli subnets emission set|increase|decrease|set-value`). Mineiros ficam com pelo menos 33%, o dono com 0 a 33%. https://www.bittensor.com/releases/etao (por verificar)
  - Implicação: a parte dos mineiros pode mudar por decisão do dono; vigiar em cada subnet candidata.
- [TEAM] Novelty Search semanal (Mars, moderador): SN80 a 01/10, SN10 a 08/10, SN4 a 15/10, eTAO a 22/10, call com 5 equipas a 19/11 (SN118 Ditto, SN23 Nav, SN90 KubeTEE, Cathedral, Raleigh/CA), e X Spaces a 26/11 e 03/12.

### #13 dataverse (https://discord.com/channels/799672011265015819/1185617142914236518), 18/11 a 07/12/2026
- [TEAM] vtruba (Owner, Macrocosmos):
  - 19/11: ~56k pedidos on-demand em 2 semanas; correção a caminho para usernames do X sem dados; reward de gravity/S3 vai subir; Arctic Shift só é usado como fallback desde setembro.
  - 27/11: PR #933, sobre engagement falso e aumento do reward de S3.
  - 07/12: PR #947, correção do exploit de inflação de tamanho P2P; PR #946, verificação da assinatura do dendrite.
- [COMMUNITY] Membro da comunidade:
  - 18/11: as APIs oficiais do X e do Reddit são mais baratas que a Apify; os dados frescos do Reddit são penalizados; acha a subnet "dead".
  - 06/12: exploit em que registos do Reddit foram aceites com ~20× o tamanho real. Foi confirmado pela equipa com o PR #947.
- [COMMUNITY] Membro da comunidade: 239 de 247 mineiros ganham alguma coisa (bate com a chain); admite que o modelo precisa de "a real overhaul".
- [COMMUNITY] 21/11, membro da comunidade: "val 3 zeroing everyone" (não verificado).
- Moat e implicações:
  - Houve exploits de pontuação que podem ter beneficiado quem já lá estava.
  - O reward de S3 mede volume, o que reforça a vantagem dos incumbents.
  - Um mineiro novo estava à espera das correções para se registar.
  - Mantém-se como RED FLAG.

## Lote 2: lido a 2026-12-07 ~22:44 (Lisboa)
Inventário: discord-inventory-2026-12-07.txt, com ~190 canais; ~130 ativos e 11 inativos há mais de 60 dias, mais as regras e as FAQs.

### #79 mvtrx, 30/11 a 07/12 (TEAM: "7/." Owner; "6/." publica as release notes oficiais)
- TEAM, 07/12: a versão 0.6.9 entra na mainnet; o layout de 384 books abre a ~10/12. A latência por round passa a contar com mais books.
- TEAM, 04/12: muda a pontuação. O making credit passa a ser medido pelo spread realizado a 20 s, com floor de 0,15, e skill_min_t passa a 2. A correção de trading coordenado é generalizada e as fees mudam em sim 0/1/3.
- TEAM, 01/12: uma key nova começa com "De-beta Eligible" a 0 até cobrir books suficientes durante um lookback completo de 3 h simuladas. Ganha só depois de transacionar.
- TEAM, 07/12: grupos que rodam keys têm cerca de 2/3 dos slots e da paga. "What they are paid for is within the rules but partly not what the rules are meant to pay"; a 0.6.9 retira o making credit em fills perdedores.
- COMMUNITY: acusação de manipulação, com ~60 registos por dia e independentes desregistados em 2 a 3 dias. Contraponto: há hotkeys com mais de 1 mês. Queixa sobre a queda do alpha.
- Leitura de moat: o incumbente organizado (rotação de keys) tem vantagem; a equipa está a tentar nivelar. O risco para um novo é o desregisto rápido. Não há menção a requisitos de hardware.

### #24 mscomputer, 03/12 a 07/12 (TEAM com a tag [Miss]: caleb, responsável pelo negócio; root, dev de backend)
- TEAM: a equipa core tem 6 pessoas anónimas, há um dashboard em https://stats.ms.computer/ e vão sair funcionalidades pagas de hosting.
- COMMUNITY: dúvidas sobre se existe procura real ("only miners are using it"). Queixas de que as emissões não cobrem os custos das máquinas, de mineiros qualificados sem receber sandboxes, de incentivo a 0 depois de uma requalificação inesperada, de incentivo em níveis fixos com todos abaixo do nível mais baixo, e de não conseguirem fazer unstake.
- As queixas técnicas foram encaminhadas para tickets, sem resposta pública. Leitura: a mecânica de pagamento é opaca e por qualificação ou tiers. Isto piora a SN24.

### #50 synth, 04/12 a 07/12 (TEAM: consτ como líder; Arbos é o bot oficial; jamesross, ex-dono, agora conselheiro)
- TEAM: bugs de pontuação confirmados. Keys ausentes ganharam peso depois do choque de 29/11, e há um enviesamento de drift no paper trader. O paper book perdeu ~$48k no crash de 3 a 5/12.
- V1: a paga é o crédito sobre o modelo da casa nas últimas 72 h, com floor 0. O rank não conta.
- COMMUNITY: ~18 keys novas por dia, imunidade de 9,1 dias, e quem tem peso 0 numa epoch é desregistado. 85 das 124 keys ativas tiveram peso 0 pelo menos uma vez desde 04/12.
- TEAM: "20x multiple factor between miner emission and PnL"; plano de pôr receita e lucro de trading num contrato para os holders de alpha. A comunidade levanta risco legal e de valores mobiliários.
- COMMUNITY: a key do grupo do ex-dono tem ~566k alpha com 0 em stake bloqueado, contra ~255k bloqueados pela equipa.
- Leitura: o risco de desregisto é alto mesmo para mineiros ativos e o regime de pontuação é instável. Não há requisito de hardware.

### Pins
- #announce: só pins antigos (2021/2023).
- #13: o log de releases mostra resets de score repetidos (v1.18.0, v1.18.4), burn de emissão 90%→70%, reward S3 = linhas × 300 B × coverage², e expoente de credibilidade 2,5. Confirma a vantagem de volume.

## Lote 3: lido a 2026-12-07 ~22:47 (Lisboa); só as últimas ~25-35 mensagens, sem pins
### Rede (#releases, #general)
- TEAM (bot RaoFoundation), 03/12: runtime v498 com gamma transferível entre coldkeys (`btcli gamma deposit/withdraw/transfer`), correção do reveal de weights depois de hotkey swap e `btcli overview` por UID.
- TEAM, 05/12: proposta da v499 com `disassociate_hotkey`. Em multi-mecanismo, os indexers passam a mostrar uma Emission maior, mas a paga não muda. A remoção da whitelist de gamma passa a parte pendente para os miners.
- Links: github.com/RaoFoundation/subtensor/releases e bittensor.com/releases/v498-upgrade.
- COMMUNITY: debate sobre shorting e lending de alpha. TEAM (Taostats): carteiras pós-quânticas já disponíveis na extensão Taostats.
- COMMUNITY (post de Subnet Summer no X, 29/11): o top 1% de UIDs leva 67% da paga dos miners, o top 10% leva 91% e os 50% de baixo dividem 1%. Há 5 808 UIDs com ganhos acima de 0. Por verificar.
### Subnets
- SN1 apex: COMMUNITY diz que o set escondido é sondado com muitas hotkeys e que se submetem cópias irmãs do vencedor, o que funciona como lotaria. TEAM (Macrocosmos): na Wiki Compression v0.2.0 a amostra passa a ser secreta. Há moat de sybil.
- SN2 danilabs: TEAM diz que o workflow de miner ainda está em teste e que o baseload vai subir. COMMUNITY reporta o bug do max_concurrency no v0.2.2. Não há resposta clara sobre se novos miners recebem peso.
- SN3 teutonic: treino com datasets da NVIDIA Nemotron e avaliação reprodutível. A comunidade diz que as coroas iam para quem tinha GPUs de topo. É GPU pesada.
- SN4 targon: double-count na receita pública, corrigido. O suporte passou para o Discord da Targon.
- SN5 hone: TEAM (Owner) diz que "several teams competing" e que os testes ficaram mais duros. COMMUNITY aponta a vantagem de custo de quem tem vários slots.
- SN6 numinous: anti-duplicação semântica em vigor; perguntas fechadas baseadas no knowledge graph esta semana.
- SN7: a competição na Hyperliquid está ativa; o bot de parâmetros mostra o min_burn a passar de 0,1 para 0,2 TAO. Continua RED FLAG.
- SN8 vanta: em rumo a prop-trading. A transparência só vai até 28/11.
- SN9 iota: um participante (papel TEAM não confirmado) diz que só funciona em macOS, sem NVIDIA e sem Linux. Precisa de mais de 200-300 Mbps e há fila de registo.
- SN10: coldkey swap do owner e de 2 validadores a 04/12; dono incerto. É RED FLAG de governança.
- SN11 trajectory-rl: exige Intel TDX (VM confidencial) com aprovação manual do hardware. Lançou o Sandbox em trajrl.com.
- SN12 horde: TEAM (bot de config), 03/12: classes de executor passam a 8c/16GB=50 e 4c/8GB=50, portanto CPU pequeno conta. O miner de referência não é incentivado e tem de bater a baseline. A fábrica de IA tem lançamento público em dez/2026. É candidata a analisar com CPU barato.

## Lote 4: lido a 2026-12-07 ~22:51 (Lisboa), SN14-30; só as últimas ~10-15 mensagens visíveis
- SN14 cacheon: COMMUNITY suspeita de fuga ou cópia de código selado antes da avaliação, sem resposta. O owner está doente e a avaliação na mainnet está por arrancar. RED FLAG por agora.
- SN15 oro: TEAM diz que o mecanismo de incentivo muda esta semana, depois de queixas.
- SN17 404-gen: TEAM baixa o orçamento por prompt de $5 para $3 na Round 10. COMMUNITY diz que o custo de geração é muito alto face ao incentivo. É GPU.
- SN18 zeus: dashboard em https://dashboard.zeussubnet.com/. COMMUNITY levanta 50% da emissão alocada a uma "Innovation Wallet", sem resposta, e um validador ausente desde ~28/11. Os miners fazem previsões meteorológicas.
- SN19 blockmachine: os miners correm nós RPC. Recompensa de topo: só 3 archive nodes e 10 full nodes elegíveis. Precisa de hardware real. RED FLAG para iniciantes.
- SN20 witness: inativa. COMMUNITY acusa self-mining.
- SN21 adtao: TEAM confirma self-mining do operador. Repo em github.com/ippcteam/SN21-adtao e leaderboard em adtao.io/sn21. Os miners submetem um container. Há moat do operador.
- SN22 desearch: problemas de validadores, cortes na paga com custos de GPU iguais e menção a whitelist. Mantém RED FLAG.
- SN23 trishool: Null Consensus, com um só validador a definir pesos. eTAO: miners 33%, validadores 41%, owner 18%, burn 8%. Só 2 miners escolhidos à mão, com 8× H200. Não serve.
- SN25 ur: os miners fornecem largura de banda. COMMUNITY diz que os top 2 miners são do owner. As demand deposits estão ativas (ur.xyz/mainnet, @urnetwork).
- SN26 pocket: registo de ~1 TAO, o vencedor leva tudo e o vencedor atual é do owner (TEAM confirma). RED FLAG.
- SN27 komms: 100% de burn e mineração privada até à app completa em janeiro. Não há nada para minerar.
- SN28 gm: o owner é o mogmachine (Taostats). O produto é a SayGM. Sem info de mineração.
- SN29 hotfloat: canal morto.
- SN30 endure: o min_burn desceu de ~1 para 0,25 TAO a 02/12. Os resultados de 30 dias são ponderados por maturidade, o que favorece incumbentes. COMMUNITY diz que a emissão é insuficiente. Faz previsões para mercados de lending (@EndureNet).

## Lote 5: lido a 2026-12-07 ~22:54 (Lisboa), SN31-49; ~1-2 semanas por canal, sem pins
- SN31 recall: TEAM, 03/12: min_burn sobe de 0,25 para 0,99 TAO, de forma temporária. Produto em rec4ll.com. Planeiam TEE (Intel TDX), com requisitos anunciados antes.
- SN32 itsai: Humanizer com o rei a levar 85%, depois 10/5%. Cada avaliação custa $100-150 e é paga com depósito em TAO. O bundle do rei fica público 12 h depois e pode ser copiado. É winner-take-most: RED FLAG.
- SN33 ready: COMMUNITY diz que o EMA de 0,1 impede novos miners de chegar ao score real antes do fim da imunidade, e que uma baleia tem 198 UIDs (52 registados em 24 h a ~0,09 TAO). TEAM (dev) vai rever. Há sybil: RED FLAG.
- SN34 mind: o miner submete um modelo de routing, que corre num worker alojado sem rede. Competição de modelo de topo.
- SN35 ttedu: os miners são agências de tutoria com aulas ao vivo, e o owner tem agências oficiais próprias. Não serve.
- SN36 weir: marketplace de GPUs (RTX 5090/PRO). Precisa de GPU.
- SN37 aurelius: lanes de SAE bench (github.com/Aurelius-Protocol/Aurelius-Protocol). COMMUNITY diz que só um validador tem permit e que está sem pesos há 5 dias.
- SN38 chronos: avaliação em TEE, modelo ≤2,2B. COMMUNITY fala em self-mining, por verificar.
- SN39 kokoah: miners fazem trading na Hyperliquid e a builder fee é a receita. Leaderboard em kokoah.com/subnet/leaderboard. Exige capital de trading.
- SN40 ralph: em burn até haver um novo mecanismo.
- SN41 almanac: trading em mercados de previsão (@almnc_ai).
- SN42 cadmind: TEAM diz que há waitlist de admissão e que os hotkeys em espera podem ser desregistados. Cada novo miner gasta ~$100-200 em inferência (LLM via API). Há um impostor a enviar malware por DM; os oficiais são github.com/cadmindai e cadmind.ai.
- SN43 graphite: owner diz que está à venda e para não comprar. RED FLAG.
- SN44 score: COMMUNITY aponta exploits e um miner com 6 meses sem resultados. Mantém RED FLAG.
- SN46 instant: TEAM, 05-07/12: v2 é um marketplace de inferência. O miner fornece API keys com créditos de fornecedores na whitelist (DeepInfra, Engy, etc.) através de um proxy num enclave Phala TDX. Corre em CPU/VPS com o CLI em github.com/Subnet46/v2-sn46-miner-proxy. O custo são os créditos e a conta Phala Cloud. Tráfego real desde 07/12, e os miners externos passaram de ~35 para até 380 streams. É candidata: falta verificar se a paga cobre os créditos.
- SN47 optia: canal a ser reclamado; min_burn de 0,1 TAO.
- SN48 quantum-c: computação quântica (github.com/qbittensor-labs/quantum-compute). Requisitos pouco claros (stake de 5k alpha?).
- SN49 nepher: coldkey antiga do owner comprometida e alpha despejado. RED FLAG.

## Lote 6: lido a 2026-12-07 ~22:57 (Lisboa), SN51-66; ~1-2 ecrãs por canal
- SN51 lium-io: aluguer de GPU. Nada relevante.
- SN52 e SN59 unclaimed: TEAM (Kat, CM) desaconselha participar em subnets sem dono; na SN52 a emissão está desligada. RED FLAG.
- SN53 engy: inferência em GPUs de datacenter (8×B300), sem pool para RTX 5090. A penalização de uptime começa na epoch 26 (09/12). COMMUNITY queixa-se de levantamentos sem resposta. Não serve.
- SN54 yanez: dashboard em tao-ui-dashboard.yanez.ai, Phase 5 em sandbox. COMMUNITY reclama de pagamentos atrasados.
- SN55 niome: king-of-the-hill com margem de 2,5% para destronar e submissões pagas. COMMUNITY acusa cópia do modelo do rei. RED FLAG.
- SN56 gradients: COMMUNITY reporta um validador desconhecido, cuja coldkey tem 303 hotkeys, a puxar repos privados dos miners. TEAM (owner) diz que a segurança é responsabilidade de cada miner. Torneios com GPU.
- SN57 roa: testnet 615. Anti-sybil por linked_uids e juízes cegos de 3 famílias de modelos (roa-network/roa-subnet, @RepublicofAgent). Vigiar quando for para a mainnet.
- SN58 attune: robótica com gravação de vídeo. Mantém RED FLAG.
- SN60 bitsec: miners usam OpenRouter (custo de API) e aguardam nova competição. Sem resposta da equipa.
- SN61 red-team: o desafio BV-2 é competitivo (>20 passes por dia) e o BEX vai ser descontinuado. Mantém RED FLAG.
- SN62 ridges: dono ausente e alegada aquisição pela Latent, que estaria a vender. Mantém RED FLAG.
- SN63 enigma: quebrar chaves ECC numa 1×PRO6000 durante 4 h; COMMUNITY diz que passar é sorte. GPU.
- SN64 chutes: inferência em GPU; o billing é feito através de Gamma.
- SN65 tpn: compressão de modelos, o vencedor leva tudo. GPU.
- SN66 conjectures (Dendrite): competições de kernels; novas competições de agentes em desenvolvimento.

## Lote 7: lido a 2026-12-07 ~23:01 (Lisboa), SN67-84
- SN67 harnyx: miners com BYOK (chave própria de pesquisa Octen) e SDK em github.com/harnyx/harnyx (@harnyx_ai). Baseada em API, provavelmente corre em CPU. Por analisar.
- SN68 nova: o miner submete código gerador de moléculas. O campeão só cai com +0,1 e 4 vitórias, o que é um moat do campeão. Links: github.com/metanova-labs/nova-blueprint.
- SN69 herald: PR e media, parece pré-lançamento.
- SN70 fugal: o owner fala em burn e lock de alpha. Sem detalhes de mineração.
- SN71 leadpoet: proibido fazer logging das chamadas aos modelos; há burn parcial.
- SN72 coldev: miners submetem PRs ao repo dtaostats e fazem commit on-chain. Código Python, sem hardware.
- SN73 elenost: não está viva depois do owner swap. RED FLAG.
- SN74 gittensor: sem equipa visível.
- SN75 hippius: COMMUNITY diz que um miner tem metade dos dados armazenados, por verificar. Há moat de storage.
- SN76 ormas: TEAM: SDK v0.0.6 (github.com/heroncovelabs/ormas-subnet), instalação com install.sh, depois `ormas-miner register` e `doctor`. Tarefas de código Python/Node graded, com qualquer modelo. O slot parece pedir email à equipa. É baseada em API ou LLM. Por analisar.
- SN77 liquidity: houve um exploit e é preciso re-registar no xn77.xyz. O miner fornece liquidez, o que exige capital.
- SN78 sentinel: onboarding só por convite, com teste de hardware; trial de 1 semana.
- SN80 openroboto: tarefas presas; robótica.
- SN81 reliquary: só 10% da emissão vai para a tarefa base; geração em Qwen (GPU). Sem receita.
- SN82 noah: o burn de miners continua ligado. O moderador diz que há um forte grandfather effect e que os novos quase não têm hipótese. RED FLAG.
- SN83 cliqueai: COMMUNITY (auditoria) diz que 6 frotas têm 232 de 256 UIDs, com gamma 32. RED FLAG (confirma).
- SN84 soren: sem tráfego para miners, acusações de self-mining. RED FLAG.

## Lote 8: lido a 2026-12-07 ~23:05 (Lisboa), SN85-102; só as últimas ~15-25 mensagens
- SN85 vidaio: a comp 007 é dobragem de vídeo, offline numa A100 80GB. GPU.
- SN86 unclaimed: sem dono. RED FLAG.
- SN87 provenonce: em shadow rounds sem pagamento; ainda não paga na mainnet. github.com/provenonce-ai/sn87-provenonce-public. Vigiar.
- SN88 investing: MetaTrader a 55%. Mineração por estratégias de trading.
- SN89 infinitequant: desafios exigem 500 alpha em stake, o owner não responde e as alterações de score penalizam hotkeys novos. RED FLAG.
- SN90 kubetee: TEE e gamma em integração; hardware desconhecido.
- SN91 cascade: king-of-the-hill e cópias quase idênticas do rei; barra fixa de 3%. Moat do rei.
- SN92 reax: as regras mudam sem aviso; TEE opcional.
- SN93 bitcast: minerar no X exige 15 000 alpha em stake. RED FLAG (barreira de capital).
- SN94 cathedral: sem dados.
- SN95 actual: desconfiança forte no owner. RED FLAG.
- SN96 verathos: o owner anuncia o fim do desenvolvimento e handover, com vendas semanais. RED FLAG.
- SN97 ingot (Dendrite): 3 slots, um por competição, o vencedor leva tudo. RED FLAG para iniciantes.
- SN98 neverplayalone: npabench com agentes open source; perguntas sobre self-mining.
- SN99 axonry: investimento de 100 TAO; o vencedor atual é o tesouro.
- SN100 cortex: equipa calada.
- SN101: alegada farm de 116 hotkeys. RED FLAG (confirma).
- SN102 connito-ai: submissão de modelos no HF; validador em baixo no fim de semana.

## Lote 9: lido a 2026-12-07 ~23:09 (Lisboa), SN103-128; só as últimas ~12-20 mensagens
- SN103 terza: sem dados de mineração.
- SN105 beam: room workers com download de chunks do HF; uma falha baixa a fiabilidade durante 24 h.
- SN106 nodexo: executores GPU (5090/B200). GPU.
- SN107 minos: miners usam agentes de código (Codex, Claude) em tarefas genómicas; rounds pré-commitados (github.com/minos-protocol/minos_round_selector). Custo de API. Por analisar.
- SN108 chipforge: Quest 3, melhoria mínima de 10%.
- SN110 greencompute: rendas de GPU via Gamma.
- SN111 claims: extração de resultados científicos com pipeline (GitHub DeSciClaims/Claims v2.1.0); rescoring depois de bug. Por analisar se for CPU.
- SN112 thor: anotação para robótica; primeira receita de $20k e buyback de 26,99 TAO.
- SN113 elo: registo de 1 TAO, round 1 ~10/12.
- SN114 bitts: ex-SOMA (Dendrite), produto novo.
- SN117 everyframe e SN119 satori: só promo.
- SN118 ditto: duelos de geradores, scoring lento.
- SN121 sundae-bar: o miner submete skill bundles (SKILL.md ≤10 KB) para um agente deepseek; os juízes são Claude haiku. Só texto, provavelmente CPU. COMMUNITY pergunta sobre multi-hotkey e cópia dos bundles públicos do top 10. Por analisar.
- SN122 cookingtao: mineração por UI; receita em novembro de $97,73.
- SN123 mantis: trades com stop <50 bp ficam inválidos.
- SN126 attelier: miners ainda "coming soon".
- SN128 byteleap: alegação de self-mining do owner.

## Lote 10: lido a 2026-12-07 ~23:14 (Lisboa); canais de testnet (t・), #assign e #help
- t163 safe-scan, t450 engram: nada relevante.
- t292 polaris (Cathedral): agregação de compute confidencial; sem passos de miner.
- t395 entangle: testnet parada desde junho.
- t444 safeguard: auditoria de segurança de IA com mineração por IA ou humano no loop (github.com/MichaelTrestman/Safeguard-Subnet).
- t498 canopy-mrv: anotação de imagens de satélite com modo agentic que exige GEMINI_API_KEY e porta aberta. É testnet; vigiar se for para a mainnet.
- t501 taostatus: marketplace de agentes de auditoria; testnet de produção a 08/12.
- t601 slopninja: deteção de texto de IA com modelos ONNX; mainnet no final do inverno. Guia em github.com/sam0x17/slop-ninja.
- #help: maioritariamente burlas e disputas de coldkey. TEAM (CMs) remete para #faqs e avisa que a maioria das DMs são burlas.
## Leitura completa: SN0-128 lidas até 2026-12-07 (amostras recentes, sem histórico profundo).
Candidatas para análise quantitativa: SN12, SN46, SN76, SN67, SN121, SN107 e SN79 (já seguida).
