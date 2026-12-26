# Crivo 3, lote D: síntese

24 registos: 2 incluídos com texto integral (R230, R363), 19 pendentes de PDF, 3 excluídos por E4 (R054, R106, R149, clonagem em inventário RFID). Pendentes avaliados só pelo resumo.

## Temas por QI

**QI1.** Os ataques documentados concentram-se na camada 0: relay contra sistemas de acesso RFID de edifícios (R093), clonagem RFID como módulo de pentest físico (R123) e inundação BLE com Flipper Zero e HackRF (R377). A única classificação transversal de acesso próximo é R362, ainda sem resumo. R274 dá a exploração de interfaces de hardware como categoria mais frequente em 14 133 registos, sem a definir.

**QI2.** É o tema dominante: deteção de clones RFID (R341, R350, R363) e deteção de relay NFC (R220, R229, R230). Registos PACS só em R233 e R239.

**QI3.** Contramedidas quase só de prevenção, por segundo fator ou credencial dinâmica: código rotativo com SHA-256 (R045), OTP por GSM (R130), impressão digital (R136), face e cruzamento de linha (R347) e distance bounding (R232). Nos referenciais, R380 junta ATT&CK (ataque) e D3FEND (defesa) no setor marítimo; R245 mapeia fluxos de transporte para ATT&CK e MITRE ESTM; R271 cria uma matriz ATT&CK-LoRaWAN com 18 técnicas, que inclui jamming na camada física e gateways falsos; R274 cita ATT&CK e OWASP sem mapear para eles. Nenhum destes cobre RFID, NFC, USB ou implantes de rede, e nenhum menciona NIST CSF, ISO 27001 ou NIS2.

## Deteção por telemetria

- Sinal rádio na camada física: impressão rádio I/Q (R363, R220), estimativa de canal OFDM (R229).
- Trajetórias espaço-temporais das leituras (R341), análoga à "viagem impossível" em PACS.
- Sensores ambiente do telemóvel: R230, com resultado negativo.
- Registos de controlo de acesso, CCTV e comandos no posto, correlacionados: R233; biometria e comportamento: R239, R347.

## Como se avalia

Predomina o laboratório (R093, R220, R229, R341, R347, R363), muitas vezes com SDR. R230 é o único ensaio de campo (252 utilizadores, 4 locais, 1000 transações por sensor), mas os pares ilegítimos resultam de cruzar transações, sem relay físico. R363 também não testa um clone real: mede a classificação de etiquetas legítimas. Análise teórica ou simulação em R232 e R245. As métricas são exatidão, F1 e EER (R220: 97,6 %, EER 1,9 %; R230: melhor EER cerca de 10 %), falsos negativos (R229: até 10 %), FAR e TAR (R347: 0 % e 86,67 %) e latência (R347: cerca de 918 ms). Ninguém reporta custo nem falsos positivos em operação real.

## Lacunas

1. Nenhum mapeamento de ataques das camadas 0 e 1 para ATT&CK, D3FEND, NIST CSF, ISO 27001 ou NIS2; as matrizes de domínio (R245, R271, R380) cobrem outros setores. Lacuna central da QI3.
2. Deteção avaliada contra o ataque real é rara; a evidência mais robusta (R230) é negativa e R220 contradiz-a com um dataset de origem por confirmar.
3. Telemetria PACS quase ausente (R233) e nada liga eventos de leitor ao SOC.
4. Contramedidas avaliadas sem atacante (R045, R130, R136) e sem métricas.
5. Grande parte da deteção de clones assume UHF de inventário (R363 e os excluídos), não crachás HF ou LF.

## Estudos mais fortes

- R230: ensaio de campo grande, dados abertos, evidência negativa sobre sensores ambiente.
- R363: impressão rádio com 200 etiquetas e dataset aberto; mostra a fragilidade entre canais.
- R229: deteção de relay em hardware SDR com taxas de FP e FN.
- R271: matriz ATT&CK de domínio com PRISMA, precedente de estrutura para o PHLIPPED.
- R362: provável taxonomia de acesso próximo para a QI1, prioridade na obtenção do PDF.
- R380: par ATT&CK e D3FEND num domínio específico, precedente de método para a QI3.
