# Síntese do lote 1 (crivo 3 sobre texto integral, ronda 2)

26 registos: 23 incluídos, 3 excluídos (R178 por E5 a favor de R158; R245 e R404 por E4).

## Temas por QI

QI1. Poucos estudos tratam o ataque como objeto. R153 junta BadUSB a um canal encoberto 802.11 para atravessar redes isoladas, R029 caracteriza a desautenticação lançada de um Flipper Zero, R358 mostra que o UWB HRP pode ser encurtado e R369 constrói um injetor HID que imita tempos humanos. Nenhum propõe taxonomia.

QI2. Grosso do lote: HID/USB (R001, R005, R009, R019, R071, R369) e rogue AP (R023, R063, R109, R044), mais implantes (R013, R056), RFID (R341, R229) e rádio industrial (R102).

QI3. Prevenção sobretudo no acesso a veículos (R037, R081, R185) e PACS (R130), mais uma de sensibilização (R345). Só R102 liga deteção a resposta normativa (IEC 62443); nenhum incluído mapeia para ATT&CK, D3FEND, NIST CSF, ISO 27001 ou NIS2.

## Deteção agrupada por telemetria

- Posto (teclas, processos, eventos PnP): R001, R005, R071, R009. A regra dominante, o intervalo entre teclas, é derrotada por R369 (exatidão de 99 % para cerca de 53 %).
- Descritores e tráfego USB: R019 (descritores submetidos à mão), R369 (pacotes URB).
- Rede e 802.11: R023 (falha de ARP), R109 (beacons, SVM de uma classe), R063 (RSS).
- Camada física e RF: R102 (IQ), R229 (canal OFDM), R029 (espetro), R037 (forma de onda do comando), R056 (emanações EM), R013 (tensão no RS485).
- Registos de leitura: R341 (trajetórias RFID impossíveis), diretamente transponível a registos PACS.

## Como se avalia

Domina o laboratório com amostras pequenas: 10 tentativas (R009, R071), 50 cargas (R001), 15 sinais por veículo (R037). Simulação pura em R013, R102 e R358. Avaliação em ambiente real só em R023 (café, ataque emulado), R341 (dados de feira com clones sintéticos) e R345 (inquérito). Relay real só em R229; R081 e R185 afirmam resistir a relay sem o executar. Métricas heterogéneas e sem linha de base comum.

## Lacunas

- Nenhum estudo avalia um implante de rede típico (dispositivo de baixa potência ligado à LAN); R056 usa um PC e R013 só simula.
- Os detetores HID não são testados contra injetores lentos ou adversariais, exceto em R369.
- Rogue AP em hardware dedicado fica de fora em R109, que rotula como rogue apenas AP por software.
- Faltam mapeamento para referenciais de conformidade e procedimentos de resposta.
- Transposição de RKE/PKES para acesso fixo sempre inferida, nunca testada.

## Estudos mais fortes

- R341: clonagem RFID detetada por trajetória com dados reais de cerca de 10 000 credenciais.
- R369: avaliação adversarial de detetores USB com conjunto de dados extenso.
- R019: pipeline USB com ablação, intervalos de confiança e análise de erros.
- R358: análise de segurança do UWB HRP com 1600 canais por configuração.
- R023: deteção de rogue AP validada em ambiente real.
- R229: deteção de relay com relay físico em SDR, com FPR e FNR.
