# SN24 ms.computer

**Estado (2026-12-06/07): CONDICIONAL-NÃO VERIFICADO (piorou após leitura do Discord)**

## Links oficiais
- GitHub: https://github.com/misscomputer/mscomputer-miner
- Site: https://ms.computer
- X: https://x.com/ms_computer
- Taostats: https://taostats.io/subnets/24

## Métricas (snapshot 2026-12-06, TAO = €145,72)
| Métrica | Valor |
| --- | --- |
| Custo de registo | 0,1000 TAO (€14,57) |
| Burn agora / -7d / -14d (TAO) | 0,1000 / 0,1247 / 0,1000 |
| Mineiros (UIDs sem validator permit) / a ganhar | 1023 / 1010 |
| Mediana bruta do mineiro a ganhar | €3,75/dia |
| Top 10 / top 20 UIDs (quota da emissão) | 38% / 40% |
| Coldkeys únicas / top 1 coldkey / top 5 coldkeys | 112 / 32% / 48% |
| Sobrevivência de UIDs novos ~10d / ~17d | 74% / 46% |
| Coldkeys novas (ausentes há 14d): nº / quota emissão | 50 / 22% |
| Hotkeys recentes de coldkeys conhecidas: nº / quota emissão | 483 / 27% |
| Coorte coldkeys novas @-7d: sobrevive / ganha / chega à mediana | 76% / 76% / 14% |

## Hardware / requisitos (fonte oficial)
- Linux server, Docker (amd64), iptables+root, static public IPv4/6, inbound TCP 8091/8094; sandbox lease group = 2 vCPU/6 GiB; typical 4 vCPU/16 GiB; qualification ~4h  
  Fonte: `misscomputer/mscomputer-miner docs/miner-quickstart.md, miner-oci-runtime.md`
- Custos recorrentes / notas: VPS Linux com Docker (amd64), root/iptables, IP público fixo, portas TCP 8091/8094; típico 4 vCPU / 16 GB. Qualificação ~4 h.

## Um miner novo com setup limpo consegue entrar e ganhar de forma sustentável?
Incerto. As coldkeys novas ganham perto da mediana (0,66–1,19×) e ~76% da coorte de coldkeys novas sobrevive 7 dias, mas a subnet foi relançada há ~3 semanas (a maioria dos UIDs tem <14 dias) e o código de pontuação do validador não é público (repositório do miner proprietário), por isso não é possível verificar moats. O rendimento por UID deve diluir à medida que entram mineiros.

Evidência registada na baseline: Subnet relaunched ~3 weeks ago (807/1009 UIDs <14d). New coldkeys earn ~median (0.66-1.19x). Validator scoring not public (proprietary miner repo) -> cannot verify moat; income per UID will dilute as miners join. Needs 4vCPU/16GB.

## Discord
Ver [discord-notes/notes.md](../discord-notes/notes.md), #24 mscomputer: queixas da comunidade de que as emissões não cobrem os custos das máquinas, mineiros qualificados sem sandboxes, incentivo a 0 após requalificação, incentivos em níveis fixos; mecânica de pagamento opaca.

---
Dados: [`data/baseline-2026-12-06.json`](../data/baseline-2026-12-06.json). Ganhos são brutos (sem slippage, VPS, APIs). Não é aconselhamento financeiro.
