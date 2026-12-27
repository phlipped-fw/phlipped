# Avaliação

A avaliação transforma o catálogo num número e numa lista de tarefas. É uma lista de verificação auditável cujas respostas sim ou não produzem a Physical Security Posture Score (PSPS), de 0 a 100, mais as piores lacunas ordenadas por peso.

## Como funciona a pontuação

Cada item da lista é uma pergunta de postura com um peso de 0 a 10, por exemplo se o sistema de cartões usa cartões com autenticação mútua ou se o 802.1X está ativo nas tomadas de rede acessíveis ao público. A pontuação é a soma ponderada das respostas, normalizada de 0 a 100.

Os pesos são definidos à mão, e cada item liga às técnicas ou mitigações que verifica, por isso cada item por cumprir no relatório de lacunas aponta para uma ameaça catalogada. Os pesos não estão validados. Derivá-los da severidade das técnicas verificadas e dos controlos mapeados é trabalho futuro. Ver a decisão D8 em [decisões](decisions.md) para o raciocínio.

A lista é curta e cresce com o catálogo. O [modelo de dados](data-model.md) descreve os campos de cada item.

## Um exemplo

O [exemplo completo](worked-thread.md) segue uma PME industrial, um caso construído e não uma organização real: cartões de 125 kHz e MIFARE Classic, portões do cais de carga com comandos sub-GHz, postos de trabalho partilhados no chão de fábrica e uma rede plana. As respostas, os resultados e os relatórios HTML estão em [`lab/psps_sme/`](https://github.com/phlipped-fw/phlipped/tree/main/lab/psps_sme).

| Item | Peso | Hoje | Depois de uma primeira fase |
|---|---|---|---|
| PSPS-001 cartões com autenticação mútua | 9 | Não | Não |
| PSPS-002 USB HID bloqueado com a sessão trancada | 8 | Não | Sim |
| PSPS-003 802.1X nas tomadas acessíveis | 9 | Não | Não |
| PSPS-004 monitorização de pontos de acesso falsos | 7 | Não | Sim |
| PSPS-005 anti-passback (assumido ativo) | 6 | Sim | Sim |
| PSPS-006 CCTV verificado contra ângulos mortos | 5 | Não | Sim |
| PSPS-007 MIFARE Classic não aceite | 8 | Não | Não |
| PSPS-008 cabos inventariados, bloqueadores de dados | 9 | Não | Não |
| PSPS-009 armazenamento USB desligado nos postos partilhados | 7 | Não | Sim |
| PSPS-010 Wi-Fi empresarial, sem chave partilhada | 6 | Não | Não |
| **PSPS** | | **8.1** | **44.6** |

A primeira fase é só política e configuração, e sobe a pontuação 36 pontos enquanto um cartão clonado continua a abrir todas as portas e um dispositivo largado numa tomada do chão de fábrica continua a chegar ao escritório. Até à v0.3.0 a lista não tinha item para a clonagem de MIFARE Classic (PHL-T-003) e outras três técnicas, e a mesma fase subia a pontuação de 13.6 para 59.1; hoje cada técnica tem pelo menos um item, e os dois itens de cartões continuam por cumprir depois da primeira fase. Os comandos dos portões (PHL-T-004) só são alcançados através do CCTV, e um sim ou não não consegue dizer "802.1X nos escritórios mas não no chão de fábrica". Leia a pontuação como uma contagem de cobertura, nunca como risco.

## Como correr

A implementação de referência é o `phlipped-assess`, em `tools/assess` do [repositório](https://github.com/phlipped-fw/phlipped). Lê os itens do `phlipped.json` construído.

```bash
python -m build.build
phlipped-assess run --data phlipped.json --out assessment.json
phlipped-assess report --in assessment.json --out report.html
```

O guia de [construção](building.md) cobre a instalação, e o guia de [reforço](hardening.md) diz o que fazer com cada lacuna.
