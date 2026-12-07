# SN50 Synth

**Estado (2026-12-06/07): CONDICIONAL-RENDIMENTO BAIXO (para aprender, não como rendimento)**

## Links oficiais
- GitHub: https://github.com/mode-network/synth-subnet
- Site: https://synthdata.co
- X: https://x.com/SynthdataCo
- Taostats: https://taostats.io/subnets/50

## Métricas (snapshot 2026-12-06, TAO = €145,72)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,0049 TAO (€0,72) |
| Burn agora / -7d / -14d (TAO) | 0,0049 / 0,8000 / 0,8000 |
| Mineiros (UIDs sem validator permit) / a ganhar | 245 / 102 |
| Mediana bruta do mineiro a ganhar | €2,77/dia |
| Top 10 / top 20 UIDs (quota da emissão) | 65% / 85% |
| Coldkeys únicas / top 1 coldkey / top 5 coldkeys | 91 / 16% / 51% |
| Sobrevivência de UIDs novos ~10d / ~17d | 100% / 96% |
| Coldkeys novas (ausentes há 14d): nº / quota emissão | 40 / 28% |
| Hotkeys recentes de coldkeys conhecidas: nº / quota emissão | 1 / 0% |
| Coorte coldkeys novas @-7d: sobrevive / ganha / chega à mediana | 100% / 77% / 45% |

## Hardware / requisitos (fonte oficial)
- CPU model (price-path simulation, 1000 paths); open port 8091; backtester synth-lib; no explicit min hardware in README  
  Fonte: `synthdataco/synth-subnet README + docs/miner_tutorial.md`
- Custos recorrentes / notas: CPU (simulação de caminhos de preço, 1000 paths), porta aberta 8091; sem requisito mínimo explícito no README.

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Sem moat de dados: a pontuação usa janelas rolantes (CRPS 10d/5d) com softmax, e há backtester para validar o modelo offline. Mas a emissão é muito concentrada: top 20 = 85%. As coldkeys novas têm mediana de ~€0,46/dia e 64% ganham alguma coisa. No Discord, a comunidade reporta risco alto de desregisto para keys com peso 0.

Evidência registada na baseline: 10d/5d rolling CRPS windows + softmax: no data moat, backtester available. But top20=85% of emission; new coldkeys median EUR0.46/day, 64% earning. Cheap CPU, thin margin.

## Discord
Ver [discord-notes/notes.md](../discord-notes/notes.md), #50 synth: bugs de pontuação confirmados pela equipa; ~18 keys novas/dia; 85 de 124 keys ativas tiveram peso 0 pelo menos uma vez desde 04/12.

---
Dados: [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.
