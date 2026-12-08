# SN46 Instant (v2)

**Estado (2026-12-07): OBSERVAR / cedo demais (nº 2 no [ranking de 2026-12-08](ranking-2026-12-08.md))**

## Links oficiais
- Repo: https://github.com/Subnet46/v2-sn46-miner-proxy (o org Subnet46 tem vários repos v2 atualizados a 05–07/12; o antigo `sn46-validator` está arquivado)
- Docs miner: https://instantnetwork.ai/docs/miners
- Docs ganhos: https://instantnetwork.ai/docs/miners/earnings
- Taostats: https://taostats.io/subnets/46

## Modelo (oficial)
- O miner põe chaves de API financiadas de fornecedores na whitelist (DeepInfra, Surplus, OpenScale, Engy, CheaperInference, RedPill) dentro de um proxy num enclave Phala TDX. O router da SN46 envia pedidos de clientes pelo proxy.
- Pagamento por tokens servidos: taxa de referência do modelo × (1 + bónus de velocidade de 10–20%; novos começam em 10%).
- Teto: "no request pays more than 95% of what the customer paid for it".
- Um fornecedor só qualifica se o seu custo ≤ taxa de referência. O lucro é a taxa de referência menos o custo do fornecedor.
- Tráfego repartido pela capacidade das chaves. Nenhum miner leva mais de 40% enquanto outros tiverem capacidade. Miner novo fica em "probation" até os canaries medirem a velocidade.
- Pesos auditados por epoch; se a auditoria falha, vai a "burn row" e o ganho transita.

## Métricas (chain, 2026-12-07 ~23:20–23:45 Lisboa, TAO = €141,69; vetor de incentivo)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,1 TAO (€14,17), estável nos últimos 14 d |
| Imunidade | 10 800 blocos (1,5 d) |
| Miners / com incentivo >0 | 255 / 11 |
| Incentivo pago a miners não-dono | €861,5/dia |
| Burn da emissão dos miners | 0% |
| Top1 / top10 (UIDs) | 44,2% / 99,9% |
| Coldkeys únicas (miners) / top5 coldkeys | 149 / 98,7% |
| UIDs novos <10 d: n / % com incentivo / mediana EUR/dia | 3 / 100% / €127,8 |
| Coldkeys novas (<~15 d): n / % a ganhar / mediana EUR/dia | 6 / 67% / €35,1 |
| Share do incentivo em coldkeys novas | 54% |

**Série temporal do incentivo (nó de arquivo)**
| Momento | UIDs com incentivo >0,002 |
| --- | --- |
| −4 d a −0,5 d | só o UID 238 (dono / burn_uid), ~100% |
| −0,25 d | UID 175 (idade 0,5 d) 74,1%; mais 7 UIDs com 1,6–4,7% |
| agora | UID 104 (110 d) 44,2%; UID 175 (0,8 d) 31,3%; UID 50 (0,3 d) 14,8%; UID 66 (0,2 d) 8,1%; 7 outros ≤0,4% |

Os pagamentos a miners começaram **há menos de ~12 h**. A média temporal de 14 d por coldkey não é fiável aqui por causa desta mudança de regime.

Atenção: o campo `emission` do metagraph mostrava €366/dia em UIDs de grandes stakers (dividendos com incentivo 0). Não é pagamento de miner.

## Hardware / requisitos (fonte oficial)
- Proxy em enclave Phala TDX (`tdx.small`: 1 vCPU, 2 GB) + chaves de API de fornecedores financiadas.
- Phala: $0,058/h + disco 20 GB × $0,000139/h ≈ $44,4/mês ≈ **€41/mês** (cloud.phala.com/about/pricing, atualizado 06/10/2026).
- Créditos dos fornecedores: capital de giro adiantado, consumido pelos pedidos dos clientes; o reembolso vem em alpha via emissão. Não há número oficial de volume de tráfego por miner.

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Ainda não se sabe. A favor: paga por trabalho servido, sem prémio de antiguidade, e há novos a ganhar (as 3 coldkeys novas com <1 d têm 54% do incentivo: €270, €128 e €69/dia no snapshot). Contra: só ~12 h de histórico, concentração em 4 miners (~98%), custo fixo Phala de ~€41/mês (exige ~€1,36/dia de margem; com tráfego baixo, o Phala come a margem). Sem moat de histórico ou de dados; a vantagem vem de créditos/capacidade e de velocidade.

**Veredicto: OBSERVAR 1–2 semanas** e medir a estabilidade do incentivo dos 3 novos.

## Discord
Ver [discord-notes/notes.md](../discord-notes/notes.md). [TEAM] 05–07/12: v2 é um marketplace de inferência; tráfego real desde 07/12; miners externos passaram de ~35 para até 380 streams. Coerente com a chain (incentivo aos miners começou há <12 h); o volume não é verificável on-chain.

---
Dados: [`data/ranking_2026-12-08_derived.json`](../data/ranking_2026-12-08_derived.json), [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.
