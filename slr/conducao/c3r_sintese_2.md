# Síntese do crivo 3 sobre texto integral, lote 2

Lote de 26 registos, todos lidos em texto integral: 17 incluídos e 9 excluídos (6 por qualidade abaixo de 2,5: R002, R020, R031, R073, R111, R131; 3 por E4: R203, R232, R271).

## Temas por QI

QI1. A camada 0 aparece sobretudo pela entrada sem chave automóvel. R346 é a taxonomia mais completa (103 estudos, 44 ataques, 59 defesas por camadas) e R359 descreve o RollBack, replay que força a ressincronização do recetor e funciona em cerca de metade dos veículos asiáticos testados. Na camada 1, R103 documenta uma cadeia completa com BadUSB sem fios e R158 mostra evil twin contra WPA3-Enterprise quando o cliente não valida certificados.

QI3. As contramedidas de prevenção são credenciais dinâmicas em cartões (R045), ranging sub-GHz contra relay (R024), autorização de HID por FIDO2 (R179) e configuração de clientes Wi-Fi (R158). Nenhum incluído mapeia para ATT&CK, D3FEND, NIST CSF, ISO 27001 ou NIS2; R103 só cita o ATT&CK de passagem e R346 refere ISO/SAE 21434 e UN R155/R156 como enquadramento. A matriz ATT&CK para LoRaWAN (R271) foi excluída por domínio, mas serve de precedente metodológico na discussão.

## Deteção por telemetria

- Temporização de teclas no posto: R006 (limiar de 30 ms mais palavras-chave), R342 (intervalos KeyDown para IP KVM) e R083, que prova que o canal de intervalos entre teclas tem um teto fixado pelo bInterval USB.
- Tráfego USB no kernel: R014 (usbmon com transformers leves, F1 de 92,10 %).
- Tramas 802.11: R010 (metadados de gestão), R057 (CSA cruzado com pulsos DFS) e R066 (sequências de comprimento especial e tempos de reencaminhamento).
- Camada física: R039 (amplitude elétrica do barramento RS485) e R375 (impressão RF da constelação em WirelessHART).

## Como se avalia

Domina o laboratório. Só R066 (450 ensaios num campus), R024 (ensaios de campo) e R359 (cerca de 55 veículos reais) saem do laboratório. R010 avalia só sobre dataset (AWID3) e reporta exatidões de 99,95 % e 99,96 % com atributos que podem causar fuga de informação. As métricas variam muito: taxas de deteção e FP com intervalos de confiança (R342), F1 e latência (R014), AUC e entropia (R083), ou só resultados passa/falha (R006, R057, R158).

## Lacunas

Nenhum estudo liga deteção a obrigações de conformidade. Faltam avaliações em ambiente real para HID e implantes. As contramedidas RKE são pensadas para veículos e a transposição para portões e barreiras nunca é testada. Não há telemetria de controlo de acesso físico (registos de leitores) em nenhum estudo do lote.

## Estudos mais fortes

- R342: hardware real, conjunto humano separado.
- R083: limite teórico com validação em dois sistemas operativos e atacante adaptativo.
- R014: avaliação adversarial e entre datasets, com latência.
- R039: cenário explícito de intrusão física num armário elétrico, testbed real.
- R359: ataque novo testado em veículos reais.
- R375: 120 ataques de intrusos com credenciais clonadas em infraestrutura crítica.
