# API Taostats v1 — notas de investigação

Verificado em 7 de dezembro de 2026, cerca das 10:05 WET (Europe/Lisbon, UTC+0). A chave Taostats (variável de ambiente `TAOSTATS_API_KEY`) **autentica** e devolve dados ao vivo.

A API antiga (`https://api.taostats.io/api/.../v1`) foi desligada a 9 de novembro de 2026 e responde `410` com `migration_url: https://api.taostats.io/v1`. Os caminhos `/v1/subnets` e `/v1/price/latest` não existem (`404`).

## Documentação oficial

- Referência: https://taostats.io/docs/api-reference
- Quickstart: https://taostats.io/docs/api-reference/quickstart
- Guia de migração: https://taostats.io/blog/api-migration-guide
- Anúncio da API nova (8 out 2026): https://taostats.io/blog/taostats-new-api-launch
- OpenAPI (spec ao vivo): https://api.taostats.io/openapi.json (OpenAPI 3.1, título "Taostats API", versão `0.1.0`, ~147 caminhos)
- Índice para agentes: https://taostats.io/llms.txt
- Gestão da chave: https://taostats.io/pro/api-keys
- Quotas e faturação: https://taostats.io/pro/billing
- MCP oficial da Taostats: https://mcp.taostats.io

O cliente está em [`scripts/taostats_client.py`](../scripts/taostats_client.py).

## Autenticação

- Base: `https://api.taostats.io` — todos os caminhos de dados começam por `/v1/`.
- Cabeçalho: `Authorization: <TAOSTATS_API_KEY>` **sem** prefixo `Bearer` e sem aspas.
- Formato da chave: `tao-<material>:<signature>`.
- Alternativa (browser/WebSocket): query `?authorization=`.
- É preciso um `User-Agent`. Pedidos sem ele podem levar um 403 Cloudflare 1010.

Testes com esta chave (7 dez 2026):

| Cabeçalho | Resultado |
| --- | --- |
| (nenhum) | `401` — `Authorization Token is missing. Check the Authorization header.` |
| `Authorization: Bearer <chave>` | `401` — `The Authorization Token is malformed.` |
| `Authorization: <chave>` | `200` |

## Unidades e paginação

- Montantes em TAO/alpha vêm como *strings* decimais em **RAO**: `1 TAO = 10^9 RAO`.
- Preço em `/v1/price` e `/v1/price/simple` está em **USD**.
- Preço em `/v1/subnets/pools` é o preço do alpha em TAO (string decimal).
- Frações (`incentive`, `miner_share`, `owner_share`, …) estão em `[0, 1]`.
- Coleções: `page` (default 1), `limit` (default 50, máximo 200; no metagraph atual o máximo é **256**).
- Resposta típica: `{ "data": [...], "pagination": { current_page, next_page, prev_page, per_page, total_items, total_pages } }`.
- Janela máxima de offset: `(page − 1) × limit < 1_000_000`. Para história profunda, usar `block_start`/`block_end` ou `timestamp_*` (Unix seconds).
- Existem ~135 subnets; `limit=200` cabe numa só página em pools, metrics e identities.

## Rate limits

Os limites dependem do plano (há um escalão gratuito; os pagos sobem a quota). A documentação remete para o [dashboard de billing](https://taostats.io/pro/billing). Acima da quota a API devolve:

```json
{"status_code":429,"message":"Rate Limited. Try Again Later."}
```

Não há cabeçalhos `Retry-After` nem `X-RateLimit-*`.

Observação nesta chave, no mesmo dia: cerca de **5 pedidos autenticados por janela de ~1 minuto**, depois `429`; a quota voltou a aceitar pedidos após cerca de 45 s. Um *burst* de 19 pedidos esgotou a janela imediatamente. O cliente faz *backoff* exponencial a partir de 15 s. Para *snapshots* de investigação, preferir `limit=200` e espaçar as chamadas.

`GET /v1/status` também conta (e exige autenticação).

## Endpoints úteis para mineração

Não existe `/v1/subnets`. Juntar três rotas: identities + metrics + pools.

### Preço do TAO (USD)

`GET /v1/price/simple` — só preço e *timestamp*.

Exemplo (truncado, 7 dez 2026 ~09:58 WET):

```json
{
  "pagination": {"current_page": 1, "per_page": 1, "total_items": 1, "total_pages": 1, "next_page": null, "prev_page": null},
  "data": [{"timestamp": "2026-12-07T09:58:56.096Z", "price": "157.8"}]
}
```

`GET /v1/price?asset=TAO` — *snapshot* completo (market cap, volume, variação 1h/24h/7d/…). Nesta hora o preço completo era `"158.424583529817"` USD (as duas rotas podem diferir alguns segundos). Também existem `/v1/price/history` e `/v1/price/ohlc?asset=TAO&period=1d` (`period`: `1m`, `1h`, `1d`).

### Lista de subnets, emissões, preço do alpha, custo de registo do miner

`GET /v1/subnets/metrics` — métricas operacionais. Campos importantes:

- `neuron_registration_cost` — **custo atual de registo de um neurónio/miner**, em RAO. Na SN79: `"86362980"` ≈ 0,0864 TAO.
- `emission` — TAO injetado no *pool* da subnet **nesse bloco**, em RAO (`SubnetTaoInEmission`). Na SN79: `"331007"` RAO/bloco.
- `miner_share` / `validator_share` / `owner_share` — frações da emissão.
- `registration_cost` nesta rota é o custo com que a **subnet** foi criada, não o burn do miner.
- `active_miners`, `active_validators`, `tao_from_neuron_registration_24_hours`, owner, etc.

`GET /v1/subnets/pools` — *snapshot* do *pool*: `price` (alpha/TAO), `tao_in_pool`, `alpha_in_pool`, `alpha_staked`, `market_cap`, `liquidity`, `symbol`, `subnet_emission_enabled`. `order_by` pode ser `netuid|price|liquidity|market_cap|tao_in_pool|…`.

Exemplo de *pool* (netuid 0, truncado):

```json
{
  "netuid": 0,
  "block_number": 9669442,
  "timestamp": "2026-12-07T09:58:36.000Z",
  "symbol": "Τ",
  "price": "1.000000000",
  "tao_in_pool": "5617968815435251",
  "alpha_in_pool": "1275078172323075",
  "alpha_staked": "5617966378650797",
  "subnet_emission_enabled": true
}
```

`GET /v1/subnets/identities` — `subnet_name`, `github_repo`, `subnet_url`, `discord`, `twitter`, `description`, `tags`.

`GET /v1/subnets/hyperparameters?netuid=` — `tempo`, `immunity_period`, `min_burn`/`max_burn`, `registration_allowed`, etc.

### Metagraph / neurónios

`GET /v1/subnets/metagraph?netuid=79` — *snapshot* por neurónio. `limit` até 256 (uma subnet cabe numa página). Filtros: `uid`, `hotkey`, `coldkey`, `active`, `has_incentive`, `in_danger`, `is_immune`, `validator_permit`, `search`. `order_by` default: `total_alpha_stake`.

Campos-chave: `uid`, `hotkey`, `coldkey`, `incentive` (0–1), `emission` (RAO), `registered_at_block` (bloco de registo do neurónio), `is_immune`, `in_danger`, `validator_permit`, `daily_mining_tao` (RAO; pode ser `null`), `axon`.

Exemplo truncado (SN79, top por incentive, 7 dez 2026 ~09:59 WET):

```json
{
  "pagination": {"current_page": 1, "per_page": 3, "total_items": 256, "next_page": 2},
  "data": [{
    "block_number": 9669445,
    "timestamp": "2026-12-07T09:59:12.000Z",
    "netuid": 79,
    "uid": 87,
    "hotkey": "<ss58 hotkey>",
    "coldkey": "<ss58 coldkey>",
    "incentive": "0.0120393683",
    "emission": "1778298297",
    "registered_at_block": 9651957,
    "miner_rank": 1,
    "daily_mining_alpha": "35540413557",
    "daily_mining_alpha_as_tao": "98242055"
  }]
}
```

Histórico: `/v1/subnets/metagraph/history?netuid=` (máx. `limit=200`). Agregado por subnet: `/v1/subnets/metagraph/aggregate`.

Concentração por operador: `/v1/subnets/distribution/coldkey?netuid=79` (ex.: uma *coldkey* com 42 UIDs na SN79). Também existe `/v1/subnets/distribution/incentive`.

### Custo de registo (burn) — não confundir as duas coisas

1. **Registo de miner/neurónio** (o que nos interessa para mining):
   - Atual: `neuron_registration_cost` em `/v1/subnets/metrics`.
   - Histórico: `/v1/subnets/history?netuid=79&frequency=by_day` (`by_day` = blocos múltiplos de 7200; também `by_hour` / `by_block`). Campo `neuron_registration_cost` em RAO. Exemplo: SN79 em 6 dez 2026, `"82638771"` RAO.
   - Eventos: `/v1/subnets/neuron-registration-events` (filtros `netuid`, `hotkey`, `coldkey`, intervalos de bloco/tempo).
   - TAO reciclado em 24 h: `tao_from_neuron_registration_24_hours` nas metrics.

2. **Custo para criar uma subnet nova** (não é o burn do miner):
   - `/v1/subnets/registration-cost` — um objeto, sem `netuid`. Exemplo: `"registration_cost": "213303756208"` ≈ 213,3 TAO, `is_purchase: false`.
   - Histórico: `/v1/subnets/registration-cost/history` (`changes_only=true` reduz a série).

### Burns (alpha queimado por *extrinsic*, tipo `call`)

Isto **não** é o histórico do `neuron_registration_cost`. É o contador de call-burns da chain.

- `/v1/subnets/burns?netuid=` — uma linha por *extrinsic*. Na SN79, nesta hora, `total_items: 0`.
- `/v1/subnets/burns/daily?netuid=&days=` (`netuid` obrigatório; default 30 dias, máx. 36500). `amount` = alpha queimado nesse dia UTC (RAO); `total_alpha_burned` = acumulado. `amount` pode ser `null` (não “zero”).
- `/v1/subnets/burns/total?netuid=` — acumulado atual. SN79: `"amount": "444229939662037"`.
- `/v1/subnets/burns/since-registration` — totais desde o registo da subnet (`alpha_burned`, `tao_value_burned`, `burn_count`). SN79 estava a zeros.

Exemplo `/v1/subnets/burns/daily?netuid=13&days=5` (truncado):

```json
{
  "data": [
    {"date": "2026-12-06", "netuid": 13, "block_number": 9666450,
     "timestamp": "2026-12-06T23:59:48.000Z",
     "total_alpha_burned": "835928256817056", "amount": "2103781683293"},
    {"date": "2026-12-07", "netuid": 13, "block_number": 9669474,
     "timestamp": "2026-12-07T10:05:00.000Z",
     "total_alpha_burned": "836876650042745", "amount": "948393225689"}
  ]
}
```

## Erros

Formato habitual: `{"status_code": 400, "message": "…"}`.

- `401` — falta a chave ou está mal formada (incluindo o prefixo Bearer).
- `404` — caminho inexistente (ex.: `/v1/subnets`, `/v1/price/latest`).
- `410` — caminho da API antiga `/api/…`.
- `429` — quota do plano.

## MCP oficial da Taostats (alternativa ao BittensorMCP)

Endpoint: `https://mcp.taostats.io`  
Transporte: HTTP (Streamable).  
Auth: o mesmo `Authorization: <TAOSTATS_API_KEY>` (sem Bearer).  
Grupos de ferramentas (query `?tools=`): `data` (default), `docs`, `api`.

Isto usa a mesma chave e, muito provavelmente, a mesma quota. É a opção preferível para um conector, enquanto o BittensorMCP estiver inacessível — ver [`2026-12-07-bittensormcp.md`](2026-12-07-bittensormcp.md).

## Higiene da chave

A chave só deve existir na variável de ambiente `TAOSTATS_API_KEY`. Não a escrever em ficheiros partilhados, relatórios ou *commits*. Se houver suspeita de exposição, rodá-la em https://taostats.io/pro.
