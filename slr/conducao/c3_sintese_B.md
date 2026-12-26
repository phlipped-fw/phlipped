# Crivo 3, lote B: síntese

37 registos (rogue AP e evil twin no local, rádio hostil, desautenticação de bolso, ferramentas multi-protocolo). Texto integral em 6. Resultado: 4 incluídos, 30 pendentes de PDF, 3 excluídos por E4 (R122, R133, R155). O que se diz dos pendentes é provisório.

## Temas por QI

**QI1.** Poucos estudos descrevem o atacante. Os que o fazem tratam ferramentas concretas levadas ao local: Flipper Zero e ESP8266 Deauther contra IoT (R079, R029), Wi-Fi Pineapple como rogue AP (R062), uma ferramenta ESP32 que junta portal cativo falso, injeção HID por BLE, clonagem ISO 14443-A e MouseJack (R111), e BadUSB combinado com túnel 802.11 para redes isoladas (R153). O evil twin contra WPA3-Enterprise aparece em R158 e R178, que parecem ser o mesmo estudo (possível E5). Nenhum propõe taxonomia.

**QI2.** O grosso do lote (27 registos), quase tudo deteção no cliente ou em sonda passiva.

**QI3.** Contramedidas raras: atraso na desassociação (R017), 802.11w e salto de canal (R079), validação de certificados em WPA3-Enterprise (R158, R178), isolamento por rede definida por software (R020), registo imutável das deteções (R084). Só R102 liga a reação a um referencial (IEC 62443). Nenhum estudo mapeia para ATT&CK, D3FEND, NIST CSF, ISO 27001 ou NIS2.

## Deteção por telemetria

- **RSSI e posição:** consistência de posicionamento ao estilo RAIM (R058), momentos estatísticos do RSSI em sensores de borda (R049), RSS com KNN (R063), localização e seguimento do dispositivo (R018, R022, R055). A localização é a única ponte para a resposta física.
- **Tramas de gestão 802.11:** metadados com ML (R010, R033), contagem de beacons (R018), respostas a probe no telemóvel (R041), CSA forjado (R057), varrimento de canais (R034).
- **Tempo e encaminhamento no cliente:** RTT (R060), falha ARP por duplicação de MAC (R023), sequências de comprimento de trama (R066).
- **Camada física:** erro de fase do CSI (R027, R366), espectro por SDR da desautenticação (R029), impressão RF de transmissores em redes industriais e de infraestrutura crítica (R021, R102, R375).
- **Passiva de hardware e software do AP** em ambiente industrial (R109).

## Como se avalia

Domina o laboratório com poucos dispositivos (R018 com 9 subáreas, R041 com 7 AP, R033 com 10 ataques) e a simulação sobre datasets públicos com ataques sintéticos (R010 no AWID3, R049 no HCXY, R058 com RSSI real e ataque injetado, R055). Avaliação em ambiente real é rara (R084 em 12 locais públicos, R033 em implementação ao vivo, R049 com teste de campo). Métricas: exatidão, TPR, FPR, F1 e, por vezes, latência e memória (R041, R049). Valores perto de 100% (R010, R084) vêm de datasets fechados; no teste de campo de R049 todas as amostras foram marcadas como anomalia por mudança de domínio.

## Lacunas

1. Falta a perspetiva de quem defende o espaço: o contexto é Wi-Fi público ou o telemóvel, raramente a organização com WIDS próprio.
2. Nenhuma deteção para ferramentas multi-protocolo tipo Flipper além da assinatura RF da desautenticação (R029).
3. Sem correlação com registos de controlo de acesso físico, DHCP ou NAC.
4. Sem mapeamento para referenciais de segurança ou conformidade.
5. Atacantes adaptativos (ajuste de potência, ruído modelado) são reconhecidos como limite (R049, R058) mas não testados.

## Estudos mais fortes

- **R049**: sonda de borda, simulação e teste de campo, métricas e limitações completas.
- **R058**: deteção só por RSSI com FPR controlado.
- **R041**: aplicação cliente, 100 testes por cenário, FP e latência.
- **R375**: impressão RF contra rogue com credenciais clonadas e acesso físico (pendente).
- **R109**: rogue AP industrial com dataset público (pendente).
- **R029**: caracterização RF de uma ferramenta de bolso concreta (pendente).
