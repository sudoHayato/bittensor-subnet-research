# SN7 Tensorader

**Estado (2026-12-06/07): RED FLAG**

## Links oficiais
- GitHub: https://github.com/Tensorader/subnet
- Site: https://tensorader.com
- Taostats: https://taostats.io/subnets/7

## Métricas (snapshot 2026-12-06, TAO = €145,72)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,1000 TAO (€14,57) |
| Burn agora / -7d / -14d (TAO) | 0,1000 / 0,2003 / 0,1500 |
| Mineiros (UIDs sem validator permit) / a ganhar | 252 / 138 |
| Mediana bruta do mineiro a ganhar | €6,84/dia |
| Top 10 / top 20 UIDs (quota da emissão) | 31% / 49% |
| Coldkeys únicas / top 1 coldkey / top 5 coldkeys | 232 / 6% / 21% |
| Sobrevivência de UIDs novos ~10d / ~17d | 12% / 0% |
| Coldkeys novas (ausentes há 14d): nº / quota emissão | 230 / 99% |
| Hotkeys recentes de coldkeys conhecidas: nº / quota emissão | 2 / 1% |
| Coorte coldkeys novas @-7d: sobrevive / ganha / chega à mediana | 38% / 30% / 20% |

## Hardware / requisitos (fonte oficial)
- tiny Python client posting signed positions to Tensorader API; any small VPS; Python3.10+, Ubuntu 22.04 rec.  
  Fonte: `github.com/Tensorader/subnet README`
- Custos recorrentes / notas: Cliente Python pequeno que envia posições assinadas para a API Tensorader; qualquer VPS pequeno.

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Não. A pontuação usa retorno acumulado + número de trades (o histórico acumula vantagem); o campo inteiro tem <14 dias (reset); UIDs novos ganham ~0,01–0,02× a mediana; 12% vivos aos 10 dias.

Evidência registada na baseline: Score uses lifetime return + trade count (history compounding), whole field <14d old (reset), fresh UIDs earn ~0.01-0.02x median, 12% alive at 10d.

## Discord
Bot de parâmetros no Discord mostra o min_burn a passar de 0,1 para 0,2 TAO.

---
Dados: [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.
