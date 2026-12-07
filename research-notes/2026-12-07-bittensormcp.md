# BittensorMCP — avaliação para investigação (só leitura)

Verificado em 7 de dezembro de 2026, cerca das 10:00 WET (Europe/Lisbon, UTC+0).

Conclusão: **não está utilizável neste momento**. Não o adicionar como conector. Para leituras da chain, usar a API REST Taostats v1 (`TAOSTATS_API.md`) ou o MCP oficial em `https://mcp.taostats.io`.

## O que é (segundo o repositório)

- Hub: https://mcpserverhub.com/servers/bittensormcp (entrada **arquivada**, publicada em agosto de 2026; já não está na prateleira curada).
- Repositório público: https://github.com/btmcp/pub — “Public repo for btmcp”. Criado em 2 ago 2026, último *push* em **18 ago 2026**. Não está marcado como *archived* no GitHub, mas não há *commits* depois dessa data. 0 estrelas, 0 *forks*, sem licença no GitHub (o README diz MIT). **Só documentação** — não há código-fonte do servidor.
- Site / endpoint anunciado: `https://bittensormcp.com/api/mcp`
- Registo MCP: `io.github.btmcp/bittensormcp`, *remote* tipo `streamable-http`.
- SDK de assinatura: npm `@bittensormcp/sign` (última publicação **6 jul 2026**, v0.6.0). O `repository` do pacote aponta para https://github.com/kimbo128/SignSDK, não para `btmcp/pub`.

Descrição oficial: “Hosted MCP server for live Bittensor chain reads and self-custodial on-chain writes.”

## Transporte e autenticação (documentados)

- URL: `https://bittensormcp.com/api/mcp`
- Transporte: **MCP Streamable HTTP**, só `POST`. O `llms.txt` do repo diz que `GET` não é suportado (`405`) e que **não há fluxo SSE**.
- Versão de protocolo referida: `2025-11-25`.
- Auth documentada: `Authorization: Bearer <WALLET_JWT>` (JWT de ~30 dias, obtido ao assinar um desafio `sr25519` com a *coldkey*). Também aceita o *token* no caminho: `https://bittensormcp.com/api/mcp/btmcp_YOUR_KEY` (risco de fugas em *logs* e histórico).
- Os docs dizem que as **leituras são gratuitas e não precisam de chave, *signup* ou carteira**, mas todos os exemplos de cliente incluem o JWT. O VerifyMCP, em 22 nov 2026, obteve **401** ao sondar o endpoint (ou seja, pelo menos nessa data o servidor pedia auth). Não foi possível repetir o teste hoje (ver abaixo).
- Fluxo de JWT (não testado hoje): `POST /api/auth/challenge` → assinar `bittensormcp-auth:<nonce>:bittensormcp.com` → `POST /api/auth/verify`. Interface humana: https://bittensormcp.com/connect.

**Não foram enviadas chaves, mnemónicas nem transações.** Nenhum *tool* de escrita foi chamado.

## Ferramentas (documentadas; as contas não coincidem)

O README fala de **17** leituras + **17** escritas. `llms.txt` e `PREMIUM.md` falam de **28** leituras + **28** escritas + 1 leitura *premium*. Isto é inconsistente.

Leituras anunciadas (lista do `llms.txt`), relevantes para subnets:

- `bittensor_subnet_list`, `bittensor_subnet_metagraph`, `bittensor_subnet_hyperparams`
- `bittensor_subnet_cost` (custo de **criar** uma subnet, não o burn do miner)
- `bittensor_subnet_directory`, `bittensor_dynamic`, `bittensor_swap_sim`
- `bittensor_validators`, `bittensor_neuron`, `bittensor_weights`, `bittensor_bonds`
- `bittensor_block`, `bittensor_epoch_status`, `bittensor_balance`, etc.

Escritas *premium* (~0,1 TAO/mês para um *treasury*): *stake*, *transfer*, `bittensor_register`, `bittensor_weights_set`, `bittensor_subnet_register`, … O fluxo A2 devolve um `UNSIGNED_PAYLOAD`; a assinatura é local. **Não usar** para este trabalho de investigação.

## Estado atual: DNS partido, domínio em *parking*

Em 7 dez 2026, cerca das 10:00 WET:

- RDAP: domínio `BITTENSORMCP.COM` *active*, registado em 14 jun 2026, expira em 14 jun 2027, última alteração em **17 set 2026**.
- *Nameservers* atuais: `HORIZON.DNS-PARKING.COM` e `ORBIT.DNS-PARKING.COM` (estacionamento de DNS, não a zona de produção).
- 1.1.1.1 e 8.8.8.8 devolvem **SERVFAIL**: *lame delegation*, os NS recusam queries (`REFUSED`). Não há registo A/AAAA resolúvel.
- A partir do ambiente de teste, `https://bittensormcp.com/` falha no *handshake* TLS (`unexpected eof`). Não foi possível enviar o JSON-RPC de leitura (`initialize`, `tools/list`, `bittensor_subnet_list`, `bittensor_subnet_metagraph`).

O VerifyMCP ainda descrevia o *host* como alcançável em **22 nov 2026**. Entre essa data e hoje o DNS deixou de servir o *site*.

## Sinais de alerta

- Servidor alojado **opaco**: o repo público só tem *markdown* + `server.json`. Não há código para auditar o que as ferramentas de escrita fazem com os *payloads*.
- Domínio em *parking* / DNS inacessível; entrada no MCP Server Hub já arquivada; sem *commits* desde 18 ago 2026; SDK parado desde 6 jul 2026.
- Ferramentas de escrita on-chain (transferências, *stake*, registo). O SDK `generateWallet()` imprime a **mnemónica** localmente — nunca a enviar ao servidor nem a um agente.
- JWT no URL e auth por assinatura de carteira, desnecessários para o nosso caso de só leitura.
- Documentação internamente contraditória (número de *tools*, “sem chave” vs 401 no VerifyMCP).

Nada no material público pede que se enviem mnemónicas ou chaves privadas ao servidor; o discurso é de auto-custódia. O risco principal hoje é outro: o serviço **não está no ar**, e o código de *backend* não é auditável.

## Como seria o conector *se* voltasse a ficar no ar

Só faria sentido para leituras, e mesmo assim com reserva:

```json
{
  "mcpServers": {
    "bittensormcp": {
      "url": "https://bittensormcp.com/api/mcp",
      "transport": "http"
    }
  }
}
```

Se as leituras voltarem a exigir JWT, o cabeçalho seria `Authorization: Bearer <WALLET_JWT>` (obtido pelo utilizador em https://bittensormcp.com/connect, sem entregar a seed a um agente). Não configurar *tools* de escrita.

Até o DNS e o serviço estarem de novo verificáveis, **não adicionar**. Preferir `https://mcp.taostats.io` com a chave Taostats (mesmo `Authorization` *sem* Bearer que a API REST) ou o cliente `taostats_client.py`.
