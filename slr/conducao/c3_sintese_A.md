# Crivo 3, lote A: síntese (HID/USB, cabos maliciosos, implantes)

39 registos. R086, R095 e R351 (texto integral) ficam incluídos; os outros 36 aguardam PDF, com qualidade provisória. R077, R365 e R369 não têm resumo utilizável nem pontuação.

## Temas por QI

**QI1.** Há só demonstrações ofensivas isoladas: BadUSB sobre USB Type-C (R008), BadUSB sem fios em vários passos (R103), implante de hardware em PLC com canal celular (R181), ferramenta HID que imita escrita humana (R067). As classificações existentes são de defesas (R012, R351). Nenhum estudo cruza HID, cabos e implantes de rede numa taxonomia única; R077, pelo título, é o único que junta HID e drop device Ethernet.

**QI2.** Quase tudo trata injeção de teclas no posto. Os implantes de rede aparecem só em barramentos industriais (R039, R013, R051, R104) e por emanações RF (R056).

**QI3.** As contramedidas preventivas são listas brancas e bloqueio antes da enumeração (R095, R351, R086 Tier 0, R009), autenticação do periférico (R179), cifra das teclas contra cabos modificados (R112) e formação (R344, R345). Nenhum estudo mapeia para ATT&CK, D3FEND, NIST CSF, ISO 27001 ou NIS2 (verificado no texto integral de R086, R095 e R351; ausente dos restantes resumos).

## Deteção por telemetria

- **Temporização de teclas (IKI, CPS) no posto:** R001, R002, R005, R006, R014, R071, R342, e a parte comportamental de R086. R083 prova que o polling USB limita o que estes detetores podem ver, e R014 e R369 mostram que a evasão e o envenenamento já são alvo de estudo.
- **Descritores e metadados USB:** R019, R009, R095, R086 (estrutura dos report descriptors), R179.
- **Pacotes USB no kernel ou num proxy:** R095, R014.
- **Sinais físicos fora do posto:** vibração do teclado (R343), emanações EM (R056), tensão e reflectometria do barramento (R039, R013, R051, R104).
- **Artefactos forenses:** memória RAM com eventos de driver e DHCP (R408), disco (R140), Android (R169).
- **Comportamento posterior:** processos (R071, R001), ficheiros e DNS (R351), malware em pens (R016, R203).

## Como se avalia

Domina o laboratório com um ou dois dispositivos comerciais. A simulação pesa: R086 reporta 100 % de exatidão num corpus inteiramente sintético e os autores avisam que isso não estima desempenho real; R013 e R051 só simulam. Avaliação com utilizadores reais só em R342 (18 pessoas, intervalos de confiança), R083 (84 sujeitos) e na formação (R344, R345). As métricas típicas são exatidão, precisão e recall (R019, R343, R067, R016); FP e latência aparecem em R001, R014, R086 e R342; custo de desempenho em R095 e R351. R002, R009, R042 e R131 afirmam eficácia sem números.

## Lacunas

1. Nenhum mapeamento para referenciais de segurança ou conformidade.
2. Implantes de rede em redes IT (drop devices, pontos de acesso falsos) quase ausentes; a literatura de implantes é OT e de barramento.
3. Cabos maliciosos só em R112 (prevenção) e numa demonstração em R086; nenhum detetor dedicado.
4. Pouca avaliação real; ausência de conjuntos de dados partilhados para comparar detetores.
5. Telemetria do lado da organização (NAC, DHCP, SIEM) só tocada em R408 e R351; nenhum estudo correlaciona eventos USB com controlo de acesso físico.
6. Robustez a injetores adaptativos pouco testada (R083 e R342 são as exceções e mostram limites).

## Estudos mais fortes

- **R342:** hardware real, teste separado, FP com limite estatístico.
- **R083:** limite teórico e empírico da deteção por temporização.
- **R086:** fusão estrutural e comportamental, limitações extensas (texto integral).
- **R351:** framework multicamada com gestão central e adaptador de rede USB malicioso (texto integral).
- **R343:** telemetria física independente do posto, com métricas fortes.
- **R408:** artefactos forenses reutilizáveis, incluindo DHCP.
