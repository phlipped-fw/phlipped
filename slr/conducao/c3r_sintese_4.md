# Síntese do crivo 3 sobre texto integral, lote 4

Lote de 26 registos, todos lidos em texto integral. Incluídos 19, excluídos 7: quatro por qualidade abaixo de 2,5 (R012, R042, R068, R182) e três por E4 (R107 e R239 assentam em biometria, R123 é um programa de formação sem contributo técnico).

## Temas por QI

QI1. A camada 0 traz três ataques demonstrados com hardware barato: relay sobre leitores RFID de edifícios e veículos PKE (R093), identificação e rastreio de comandos PKES a dezenas de metros (R403) e jamming como base do RollJam (R004). Na camada 1, o BadUSB ganha retorno visual por USB Type-C (R008), ataques HID partem de um telemóvel (R169) e ferramentas de bolso fazem desautenticação Wi-Fi (R079). R344 é o único que mede o ataque dentro de uma organização real.

QI2. Domina o rogue AP (R017, R022, R027, R034, R055, R062, R366), seguido do HID/USB (R339, R140, R169) e do sub-GHz (R004, R353, R409).

QI3. As contramedidas são de protocolo ou de firmware: atraso na desassociação (R017), PUF no comando (R353) e no ranging OFDM (R221), 802.11w (R079) e autorização USB externa (R008). Só R344 mapeia para ATT&CK (T1052.001, com STRIDE); R034 cita ATT&CK de passagem e R140 cita a ISO 27002. Nenhum usa D3FEND, NIST CSF ou NIS2.

## Deteção por telemetria

- CSI e impressão física do AP: R366 e o seu sucessor R027 (mesma equipa, métodos e dados diferentes, por isso não há E5).
- RSSI de beacons para localizar o AP: R022 e R055, este com rogue AP móvel e orientado à interceção física.
- Captura passiva 802.11 e assinaturas: R062 (Snort), R034 (parametrização da sonda).
- Impressão RF por SDR no sub-GHz: R409 e R353; RSSI simples contra jamming em R004.
- Tráfego USB (tamanho de pacote e tempos): R339.
- Artefactos forenses e logs: R140 (Windows) e R169 (Android), ambos na fase responder.

## Como se avalia

Predomina o laboratório (10 estudos). Há avaliação em ambiente real em R034, R221, R344, R366 e R403, e em parte em R022 e R093. Ficam só em simulação R017 e R055. As métricas variam muito: taxa de deteção (R062 91 %, R366 acima de 90,5 % com 10,3 % de FP, R027 96,6 %), exatidão (R339 90,02 %, R409 até 100 % de sinais retransmitidos), erro de localização (R055 1,2 m a 2,2 m, R221 20 cm) e métricas comportamentais (R344). Falsos positivos e latência quase nunca aparecem juntos. R353 só reporta exatidão de treino.

## Lacunas

Os estudos de RKE testam um único comando (R409) ou um banco de ensaio LoRa (R353); a transposição para portões fica por demonstrar. Ninguém combina deteção de rádio com eventos do controlo de acesso físico. A deteção de relay RFID em leitores de edifícios não aparece; R093 só demonstra o ataque. Seis incluídos não discutem limitações e nove fazem-no de passagem.

## Estudos mais fortes

R344 (5,0), R027 (5,0), R366 (4,5), R403 (4,5), R409 (4,0), com R221 e R339 logo a seguir.
