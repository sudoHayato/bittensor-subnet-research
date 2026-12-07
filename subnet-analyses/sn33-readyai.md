# SN33 ReadyAI

**Estado (2026-12-06/07): RED FLAG**

## Links oficiais
- GitHub: https://github.com/afterpartyai/bittensor-conversation-genome-project
- Taostats: https://taostats.io/subnets/33

## Métricas (snapshot 2026-12-06, TAO = €145,72)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,1010 TAO (€14,71) |
| Burn agora / -7d / -14d (TAO) | 0,0985 / 0,0959 / 0,0589 |
| Mineiros (UIDs sem validator permit) / a ganhar | 249 / 245 |
| Mediana bruta do mineiro a ganhar | €4,77/dia |
| Top 10 / top 20 UIDs (quota da emissão) | 6% / 11% |
| Coldkeys únicas / top 1 coldkey / top 5 coldkeys | 20 / 12% / 43% |
| Sobrevivência de UIDs novos ~10d / ~17d | 67% / 42% |
| Coldkeys novas (ausentes há 14d): nº / quota emissão | 2 / 13% |
| Hotkeys recentes de coldkeys conhecidas: nº / quota emissão | 211 / 84% |
| Coorte coldkeys novas @-7d: sobrevive / ganha / chega à mediana | 0% / 0% / 0% |

## Hardware / requisitos (fonte oficial)
- CPU 8 GB RAM 20 GB disk + OpenAI key (GPT-4o default) required for miners  
  Fonte: `afterpartyai/bittensor-conversation-genome-project README`
- Custos recorrentes / notas: CPU 8 GB RAM / 20 GB disco + OpenAI key (custo por pedido).

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Não. Chave OpenAI (GPT-4o) obrigatória por pedido; 211/246 UIDs são hotkeys recentes de coldkeys conhecidas (84% da emissão); 20 coldkeys; coorte de coldkeys novas: 0% sobreviveu.

Evidência registada na baseline: OpenAI GPT-4o key required per request; 211/246 UIDs fresh hotkeys of known coldkeys (84% emission); 20 coldkeys.

---
Dados: [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.
