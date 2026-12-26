# Síntese do lote C (sub-GHz, códigos rotativos, RKE e PKES)

31 registos: 4 incluídos com texto integral (R047, R157, R163, R355), 22 pendentes e 5 excluídos (R032, R124, R129 por E4; R059 por E5; R070 por E1). Sobre os pendentes, só se leu o resumo.

## Temas por QI

**QI1.** O lote é quase todo automóvel, na perspetiva do fabricante. Classes: replay simples, sem os estudos dizerem se o código é fixo ou rotativo (R355, R409), RollJam (R007, R040, R353), RollBack, que ressincroniza códigos rotativos sem jamming (R359), relay LF em PKES (R047) e redução de distância em UWB (R157, R358). A única taxonomia ampla é o survey R346 (103 trabalhos, 44 ataques, 59 defesas, em quatro camadas), também centrado no veículo. Nenhum estudo classifica estes ataques do ponto de vista de quem defende um portão, uma barreira ou um cais de carga.

**QI3.** Tema dominante, com três famílias de prevenção: autenticação criptográfica ou com PUF (R003, R007, R026, R040, R182, R404), verificação de distância (R024, R163, R081, R221) e fatores no smartphone (R185). Nenhum estudo mapeia contramedidas para ATT&CK, D3FEND, NIST CSF, ISO 27001 ou NIS2.

## Deteção (QI2) por telemetria

- **Características físicas do sinal recebido pela credencial ou pelo recetor:** impressão digital RF do sinal LF no comando (R047), CIR do recetor UWB (R157), perfil RF HODOR (R353) e deteção de sinais amplificados (R037). Detetam no próprio dispositivo, sem registo central.
- **Monitor SDR externo:** R409 classifica sinais retransmitidos com VGG16 e SVM. É o único que se instala ao lado do recetor sem o alterar, o mais próximo de um sensor purple team.
- **Contexto do smartphone:** atividade, GPS e BLE (R185, R081).

Nenhum estudo envia eventos para um SIEM nem para registos de controlo de acesso físico.

## Como se avalia

Nos incluídos: R047 usa veículos reais e ray tracing, R157 simulação e CIR reais em parques, R163 só cossimulação RTL, R355 replay em quatro veículos. As métricas são FPR e FNR (R047: 0,92 % e 0,01 % em NLoS), taxa de deteção (R157: 99,61 % com dados reais, FPR fixado em 1 %), latência e energia no dispositivo (R047: menos de 100 ms e mais 16,58 % de energia; R157: mais 3 ms e mais 1,72 % de potência) e erro de ranging (R163: ±0,27°). Os pendentes avaliam em simulação ou provas formais (R007, R040, R182) ou em laboratório (R004, R221, R353, R409), com datasets pequenos (um só comando em R409).

## Lacunas

1. Não há estudos sobre acesso fixo. Só R003 (garagem) e R182 (fechaduras) o nomeiam como alvo, embora KeeLoq e RollBack (R031, R359) também afetem recetores de portões.
2. Nenhuma telemetria chega a um SOC.
3. Nenhum estudo mapeia para referenciais.
4. Não há avaliação em operação prolongada.
5. Quase todas as contramedidas exigem trocar comando e recetor.

A coluna "nota" regista a transposição para acesso fixo. Transpõem-se melhor o monitor SDR (R409), o ranging em comandos bidirecionais (R024, R163, R081) e a ressincronização que não aceita sequências de códigos já usados (R359).

## Estudos mais fortes

- **R047** (incluído, 4,5): deteção de relay LF com cinco veículos e métricas completas.
- **R157** (incluído, 4,5): deteção do ghost peak em UWB com dispositivos COTS e ambientes reais.
- **R346** (pendente): o survey de referência, a usar no snowballing.
- **R409** (pendente): o detetor SDR externo, que é o que melhor se transpõe para portões.
- **R359** (pendente): o ataque RollBack, com evidência de campo sobre códigos rotativos.
- **R163** (incluído, 4,0): viabiliza o ranging em transceptores sub-GHz existentes, mas só foi validado em simulação.
