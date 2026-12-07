# Bittensor miner scan: notas, 2026-12-06 (dados 20:08–20:20 WET, Europe/Lisbon)

- TAO = €145,72 (CoinGecko, 2026-12-06 20:08Z). Bloco da chain ≈ 9 665 3xx.
- Ficheiros publicados em `data/`:
  - `baseline-2026-12-06.json`: baseline por subnet para comparar relatórios futuros (inclui métricas de newcomers e veredictos).
  - `chain_metagraph_2026-12-06.json`: estatísticas de mineiros por subnet.
  - `coldkey_concentration_2026-12-06.json`: concentração por coldkey (verificação de sybil/self-mining), só agregados.
  - `burn_history_2026-12-06.json`: custo de registo agora / -1d / -3d / -7d / -14d para 40 subnets.
  - `newcomer_metrics_2026-12-06.json`, `newcomer_coldkey_metrics_2026-12-06.json`: métricas de UIDs e coldkeys novas.
  - `github_status_2026-12-06.json`: atividade dos repositórios oficiais.
- Fontes: chain (bittensor SDK 10.5.0, finney + archive.chain.opentensor.ai para o histórico do burn), GitHubs oficiais (READMEs, `min_compute.yml`, docs de miner), Taostats.
- Ganhos = emissão bruta de alpha dos UIDs sem validator permit × tempos/dia × preço móvel do alpha (TAO) × TAO/EUR. É só um snapshot e exclui slippage, variações do preço do alpha e custos de API/VPS.
- Lição principal: subnets com paga "plana" mas poucas coldkeys (Tag101, CliqueAI, Desearch, ReadyAI, Harnyx) são sybil/self-mined; evitar.

Como repetir: ver [`README.md`](../README.md#como-repetir-a-recolha).
