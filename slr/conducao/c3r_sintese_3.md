# Síntese do lote 3 (crivo 3 sobre texto integral, ronda 2)

26 registos, todos lidos em texto integral. Resultado: 19 incluídos e 7 excluídos (E4: R016, R021, R165, R274; E6: R104; qualidade 1,5: R026; I5: R077, cujo PDF do editor contém outro artigo).

## Temas por QI

**QI1.** Só R362 propõe taxonomia geral: classifica operações de acesso próximo por dispositivo e abordagem e mostra que o ATT&CK só as cobre em T1200. R181 acrescenta o implante em PLC controlado por GSM e R067 um ataque HID que imita o ritmo humano. R007 e R040 descrevem replay, RollJam e RollBack em RKE, e R377 o flooding BLE com Flipper Zero.

**QI2.** Domina a deteção de AP falsos e evil twin (R011, R033, R060, R084), seguida de HID/USB (R067, R343, R408), impressão RF em NFC (R220), implantes em barramentos de campo (R051) e correlação PACS e posto (R233).

**QI3.** A prevenção é quase toda criptográfica: RKE com timestamp, assinatura ou PUF (R003, R007, R040), teclas cifradas contra cabos O.MG (R112), e dois ou três fatores contra cartões clonados (R136, R347).

## Deteção por telemetria

- Rádio no local: RSS e beacons Wi-Fi (R011, R084), tramas de gestão e ARP (R033), RTT no cliente (R060), I/Q no leitor NFC (R220), sniffer BLE (R377).
- Posto: timestamps HID (R067), eventos de diagnóstico e DHCP em memória (R408).
- Física fora do posto: vibração do teclado por acelerómetro (R343), tensão do barramento RS-485 (R051), consumo do PLC (R181, pouco fiável).
- Sistemas físicos: registos de controlo de acesso, CCTV e cruzamento de linha (R233, R347).

## Como se avalia

Predomina o laboratório (11 incluídos, mais R033 com treino em dados reais). Dados reais em R011 e R084; só simulação em R007, R040, R051 e R233. As métricas mais completas estão em R067 (precisão 99,4 %, FAR 0,664 %), R343 (recall 100 %, eNoBU com 100 % de exatidão), R112 (latência adicional de 3,2 ms) e R408 (IOCs presentes pelo menos 24 h). As amostras de ataque são pequenas (10 evil twins em R033, 10 clonagens em R136) e a AUC de 1,00 em R084 sugere sobreajuste. Nenhum estudo RKE executa jamming real (R003 evita-o por razões regulatórias).

## Lacunas

Só R362 trabalha o ATT&CK; R181 e R377 citam normas setoriais sem mapear. Nenhum estudo RKE testa a transposição para portões, embora R003 cite a garagem. Falta avaliação em organização real com atacante ativo e medição de falsos positivos ao longo do tempo. Não há deteção fiável de implantes em PLC (R181). R233 é o único que correlaciona PACS com o posto, e os números perderam-se na extração.

## Estudos mais fortes

R343 (validação física do input HID), R362 (taxonomia de acesso próximo e lacuna do ATT&CK), R067 (deteção HID com métricas completas), R408 (IOCs forenses de Rubber Ducky e Bash Bunny, incluindo DHCP) e R040 (RKE com prova formal contra RollBack). Seguem-se R112 e R033.

## Avisos

R077 precisa do PDF certo; R233 foi lido por descodificação de carateres; R016 tem referências aparentemente fictícias.
