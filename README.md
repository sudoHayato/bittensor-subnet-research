# Bittensor Subnet Research

Pesquisa independente sobre subnets da Bittensor, com foco em mining de TAO **barato e simples de montar**: custo de registo, hardware, emissões, concorrência e, sobretudo, **se um mineiro novo consegue competir com quem já lá está**.

> **Não é aconselhamento financeiro.** Os dados são snapshots de datas concretas, os ganhos são brutos (sem slippage, VPS, APIs ou impostos) e as conclusões podem ficar desatualizadas depressa. Verifica sempre nas fontes oficiais antes de registar um miner.

**Última atualização:** 2026-12-07 (leituras do Discord até ~23:14 WET, Europe/Lisbon). Snapshot de dados da chain: 2026-12-06.

## Estrutura

```
.
├── README.md                  # este ficheiro
├── research-notes/            # notas datadas: scan, regra de moats/newcomers, API Taostats, BittensorMCP
├── subnet-analyses/           # ranking + uma análise por subnet
├── discord-notes/             # notas do Discord oficial da Bittensor (só leitura) + inventário de canais
├── data/                      # baseline e dados processados (agregados, sem endereços)
├── scripts/                   # scripts de recolha e análise
└── setup-planner/             # pasta para o Bittensor Miner Setup Planner
```

## Método

1. **Fontes oficiais primeiro:** GitHubs oficiais das subnets (README, `min_compute.yml`, docs de miner), sites/dashboards das equipas, contas oficiais no X, documentação oficial da Bittensor. Depois Taostats e outros dashboards.
2. **Critérios base:** custo de registo baixo e estável; hardware acessível (CPU/VPS ou GPU barata); rácio emissões/competição; facilidade de setup; atividade e estabilidade da equipa.
3. **Regra de moats/newcomers (obrigatória):** custo de registo baixo e "parece fácil" não chegam. Para cada subnet responde-se: *"Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável, ou vai ser comido pelos incumbents?"* Avaliam-se:
   - moats de dados acumulados, scores/EMA, tempo na subnet, pontuação ponderada por volume/histórico (lendo o código de pontuação do validador);
   - sobrevivência e ganhos de UIDs e coldkeys novos na chain (snapshots agora / -3d / -7d / -14d);
   - custos recorrentes escondidos (APIs, scraping, storage, LLM, bandwidth) para chegar à **mediana**;
   - concentração da emissão por UID e por coldkey (top 10 / top 20).
   
   Se a resposta for "vão comer-te" → **RED FLAG**, mesmo com registo barato. Detalhe: [research-notes/2026-12-06-moat-newcomer-rule.md](research-notes/2026-12-06-moat-newcomer-rule.md).
4. **Discord: TEAM vs COMMUNITY.** As notas do Discord marcam cada informação como `[TEAM]` (cargo oficial, dono da subnet, Opentensor) ou `[COMMUNITY]` (membro sem cargo oficial). Só se dá como certo o que foi confirmado numa fonte oficial (GitHub, docs, X oficial da equipa). Os handles de membros da comunidade são omitidos.

## Como repetir a recolha

```bash
# cliente Taostats (a chave vem só da variável de ambiente)
export TAOSTATS_API_KEY=...        # nunca fazer commit da chave
python scripts/taostats_client.py price

# snapshots da chain e métricas (precisa de: pip install bittensor)
python scripts/collect_chain.py                 # -> chain_metagraph_<data>.json
python scripts/coldkey_conc.py                  # -> coldkey_concentration_<data>.json
python scripts/burn_hist.py 5,7,13,24,50,79     # -> burn_history_<data>.json
python scripts/snap.py now m3d m7d m14d         # -> snap_<k>_<data>.json (nó archive; ficheiros grandes, com hotkeys/coldkeys)
python scripts/newcomer.py                      # -> newcomer_metrics_<data>.json
python scripts/newck.py                         # -> newcomer_coldkey_metrics_<data>.json
```

Os scripts usam nomes de ficheiro com a data `2026-12-06`; ajustar ao repetir. Comparar com [`data/baseline-2026-12-06.json`](data/baseline-2026-12-06.json) para detetar mudanças de registo, hardware ou concorrência.

Notas sobre a API Taostats v1 (caminhos, unidades em RAO, rate limit): [research-notes/2026-12-07-taostats-api.md](research-notes/2026-12-07-taostats-api.md).

## Resultados principais (2026-12-06/07)

Ver [subnet-analyses/ranking-2026-12-06.md](subnet-analyses/ranking-2026-12-06.md). Em resumo: nenhuma subnet garante lucro consistente a um mineiro novo; SN79, SN24 e SN50 servem no máximo como teste barato; SN13 e várias outras são RED FLAG por moats, concentração ou custos escondidos.

Atualização (2026-12-07): [subnet-analyses/ranking-2026-12-08.md](subnet-analyses/ranking-2026-12-08.md). Ordem das candidatas: 1 SN79 CONDICIONAL; 2 SN46 OBSERVAR / cedo demais; 3 SN107 não para orçamento pequeno (winner-heavy); 4 SN67, 5 SN76, 6 SN121 e 7 SN12 RED FLAG.
