# Análises por subnet

Rankings:
- [ranking-deep-2026-12-08.md](ranking-deep-2026-12-08.md): **ranking profundo** de 25 subnets (as 21 do F2 + 4 borderline) com coortes de coldkeys novas de ~30/20/10 d (nó de arquivo), código de pontuação oficial, mudanças recentes de regras e custos com fonte. Resultado: **nenhuma passa** para um newcomer limpo; a SN13 só é positiva antes dos custos de scraping. Dados: [`data/ranking_deep_2026-12-08_derived.json`](../data/ranking_deep_2026-12-08_derived.json)
- [deepdive-sn50-sn92-2026-12-08.md](deepdive-sn50-sn92-2026-12-08.md): análise a fundo das duas finalistas do ranking completo, com código de pontuação, coortes de 30 d, custos e veredicto. As duas ficam **NO-GO** para iniciante com orçamento pequeno.
- [ranking-full-2026-12-08.md](ranking-full-2026-12-08.md): todas as subnets da mainnet (135) com a métrica de newcomer + filtro de hardware alargado a GPUs baratas (RTX 3090/4090). Passam no fim: SN50 Synth e SN92 REAX (ambas CONDICIONAL). Dados: [`data/ranking_full_2026-12-08_derived.json`](../data/ranking_full_2026-12-08_derived.json)
- [ranking-2026-12-08.md](ranking-2026-12-08.md): ranking quantitativo de 7 candidatas (SN79, SN46, SN107, SN67, SN76, SN121, SN12), dados da chain de 2026-12-07 23:18–23:47 Lisboa.
- [ranking-2026-12-06.md](ranking-2026-12-06.md): ranking anterior.

Dados derivados do ranking de 08/12: [`data/ranking_2026-12-08_derived.json`](../data/ranking_2026-12-08_derived.json)

| Subnet | Estado |
| --- | --- |
| [SN79 MVTRX](sn79-mvtrx.md) | RED FLAG desde o ranking profundo de 08/12 (sobrevivência a 15 d 47%, mediana no dia 15 €0); antes: CONDICIONAL |
| [SN24 ms.computer](sn24-mscomputer.md) | RED FLAG para orçamento pequeno (ranking completo de 08/12: €2/dia, 50% das coldkeys novas saem em ~15 d) |
| [SN50 Synth](sn50-synth.md) | NO-GO / RED FLAG para iniciante sem modelo com vantagem própria (análise a fundo de 08/12: regime BX desde 25/11, novos com mediana ≈ €0,20/dia); antes: CONDICIONAL |
| [SN13 Data Universe](sn13-data-universe.md) | MARGINAL / RED FLAG de moat (ranking profundo: ~€1,6–2,2/dia, 87% vivos a 15 d, só positivo antes de custos de scraping) |
| [SN7 Tensorader](sn7-tensorader.md) | RED FLAG |
| [SN5 Hone](sn5-hone.md) | RED FLAG |
| [SN22 Desearch](sn22-desearch.md) | RED FLAG |
| [SN28 SayGM](sn28-saygm.md) | RED FLAG para iniciante (ranking profundo: o validador paga ≤ o valor em USD servido, que o miner pagou ao fornecedor; TDX é alugado na Phala) |
| [SN32 ItsAI](sn32-itsai.md) | RED FLAG |
| [SN33 ReadyAI](sn33-readyai.md) | RED FLAG |
| [SN44 Score](sn44-score.md) | RED FLAG |
| [SN58 Attune](sn58-attune.md) | RED FLAG |
| [SN61 RedTeam](sn61-redteam.md) | RED FLAG |
| [SN62 Ridges](sn62-ridges.md) | RED FLAG |
| [SN67 Harnyx](sn67-harnyx.md) | RED FLAG (ranking profundo: 80% para o campeão; coortes de ~20 e ~10 d com mediana €0) |
| [SN83 CliqueAI](sn83-cliqueai.md) | RED FLAG |
| [SN92 REAX](sn92-reax.md) | NO-GO / RED FLAG para 3090/4090 (análise a fundo de 08/12: pool s1-fast acaba a 11/12 às 14:00 UTC, transição para TEE); antes: CONDICIONAL |
| [SN101 Tag101](sn101-tag101.md) | RED FLAG confirmado (ranking profundo: coldkeys novas das coortes de ~20/10 d todas desregistadas em ≤3 d; repo parado desde 14/10) |
| [SN116 Carbon](sn116-carbon.md) | RED FLAG |
| [SN120 Affine](sn120-affine.md) | RED FLAG |
| [SN124 Swarm](sn124-swarm.md) | RED FLAG |
| [SN12 Horde](sn12-horde.md) | RED FLAG (99,4% da emissão dos miners queimada no dono); nº 7 no ranking de 08/12 |
| [SN46 Instant](sn46-instant.md) | RED FLAG desde 08/12 05:33 (MinerBurned 0,997, ~€2,6/dia para miners); antes: OBSERVAR, nº 2 no ranking de 08/12 |
| [SN107 Minos](sn107-minos.md) | NÃO para orçamento pequeno / winner-heavy (registo €140); nº 3 no ranking de 08/12 |
| [SN76 Ormas](sn76-ormas.md) | RED FLAG (93% da emissão dos miners queimada; admissão pelo operador); nº 5 no ranking de 08/12 |
| [SN121 sundae_bar](sn121-sundae-bar.md) | RED FLAG (vencedor leva tudo; taxa de submissão); nº 6 no ranking de 08/12 |
| [SN31 rec4ll](sn31-rec4ll.md) | RED FLAG (paga igual a todos em modo fallback; 25% das coldkeys novas vivas a 15 d; registo €140) |
| [SN18 Zeus](sn18-zeus.md) | RED FLAG (95% para o vencedor; registo €141) |
| [SN19 blockmachine](sn19-blockmachine.md) | FORA DO FILTRO (nós archive/full; registo €141) |
| [SN25 UR](sn25-ur.md) | RED FLAG (só 10% da alocação de miners para fornecedores) |
| [SN38 ChronoLLM](sn38-chronollm.md) | RED FLAG (top 10 com decaimento 52/23/12%; treinar LLM) |
| [SN39 Kokoah](sn39-kokoah.md) | RED FLAG para iniciante (pay-to-play: emissão comprada com taxas na Hyperliquid) |
| [SN41 Almanac](sn41-almanac.md) | RED FLAG para iniciante (pay-to-play: rebate de taxas na Polymarket) |
| [SN45 AlphaRidge](sn45-alpharidge.md) | RED FLAG (primeiro a reportar ganha; newcomers ~€0,09/dia) |
| [SN51 lium.io](sn51-lium.md) | RED FLAG (precisa de GPU própria; subsídio parado abaixo do preço de aluguer) |
| [SN81 Reliquary](sn81-reliquary.md) | RED FLAG (2 GPUs 24 GB; MinerBurned 1→0 há ~4 d, reavaliar) |
| [SN106 Nodexo](sn106-nodexo.md) | RED FLAG (GPU própria; repo parado desde 07/2026) |
| [SN114 bitts.io](sn114-bitts.md) | RED FLAG (winner-take-all por elemento) |
| [SN117 everyframe.studio](sn117-everyframe.md) | RED FLAG (revenda de APIs com autorização; custos desconhecidos) |
