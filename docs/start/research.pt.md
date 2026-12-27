# Investigação

O PHLIPPED assenta numa revisão sistemática da literatura, feita com o método de Kitchenham e Charters (2007), que perguntou o que a literatura já oferece a um defensor contra ataques físicos eletrónicos de proximidade. Primeiro veio um alfa exploratório que delimitou o domínio; a revisão confirmou, alterou ou deixou em aberto cada uma das suas decisões, como mostra a página de [decisões](../decisions.md).

## As perguntas

**QI1.** Que ataques físicos eletrónicos de proximidade contra organizações estão documentados, e como são classificados?

**QI2.** Que técnicas e fontes de telemetria foram propostas para detetar estes ataques, e como foi avaliada a sua eficácia?

**QI3.** Que contramedidas de prevenção e de resposta são propostas, e até que ponto estão mapeadas para referenciais de segurança e de conformidade?

## A revisão em números

| Passo | Resultado |
|---|---|
| Fontes | IEEE Xplore, ACM Digital Library, SpringerLink, ScienceDirect; 2021 a 2026; artigos de revista e de conferência |
| Registos identificados | 444 (420 depois de retirar duplicados) |
| Relatórios avaliados a partir da pesquisa | 127 (9 pelo resumo), dos quais 91 incluídos |
| Snowballing (uma ronda para trás e uma para a frente) | 2 039 registos, mais 27 estudos incluídos |
| Estudos incluídos | 118 (112 primários, 6 secundários) |
| Qualidade | média de 4,01 em 5; estudos abaixo de 2,5 excluídos |
| Concordância numa amostra de 10 % | 95,2 %, kappa de Cohen 0,90 |

Os estudos dividem-se em quatro famílias: dispositivos USB e HID, cabos maliciosos e implantes; pontos de acesso falsos e dispositivos de rádio hostis; sub-GHz, códigos rolantes e entrada sem chave; e RFID, NFC e controlo de acessos físico. O protocolo organizou a pesquisa pelo ponto por onde o ataque entra na organização, e o PHLIPPED mantém as mesmas duas camadas: a camada 0 é o rádio e as credenciais físicas, a camada 1 é a ligação física.

## O que encontrou, e como o PHLIPPED responde

| Lacuna na literatura | Evidência | Resposta do PHLIPPED |
|---|---|---|
| Não há taxonomia defensiva para as camadas 0 e 1 | Os ataques são demonstrados uma classe de cada vez. A única taxonomia geral é feita do lado do atacante, e o MITRE ATT&CK só chega a este espaço através da T1200 (Hardware Additions). | Um [catálogo de técnicas](../techniques/index.md) com identificadores estáveis, camada de entrada, pré-requisitos, observáveis e fontes de dados, sob uma [matriz de táticas](../matrix.md) provisória. |
| A deteção é avaliada em laboratório | Dos 69 estudos primários de deteção, 54 nunca saem do laboratório ou da simulação, e só 19 apresentam alguma medida de falsos positivos. | [Regras de deteção](../detections/index.md) verificadas contra amostras positivas e benignas num gestor Wazuh real a cada alteração, e uma regra testada em hardware real (ver a [validação](../evaluation.md)). |
| Não há mapeamento para referenciais | Nenhum estudo incluído mapeia estes ataques para o NIST CSF 2.0, a ISO/IEC 27001, a NIS2 ou o MITRE D3FEND, e só um os mapeia para o ATT&CK. Uma pesquisa posterior no IEEE Xplore que nomeia os três referenciais (273 registos, DV11) também não encontrou nenhum. | 97 [mapeamentos](../mappings.md) modelados como dados: ATT&CK e D3FEND por técnica quando existe entrada (quatro técnicas da camada 0 não têm qualquer entrada no ATT&CK), NIST CSF 2.0, Anexo A da ISO/IEC 27001:2022 e artigo 21.º, n.º 2, da NIS2 por mitigação. |
| A telemetria útil fica fora do SIEM | A deteção corre dentro do dispositivo ou do agente do posto. Os registos de controlo de acessos aparecem em três estudos, o DHCP só como artefacto forense, o controlo de acesso à rede nunca. | As fontes de dados são objetos próprios, e as regras correm sobre telemetria que a organização já recolhe (criação de processos, eventos de controlo de acessos, concessões DHCP), mais um sensor sub-GHz para o replay em portões. |

A prevenção é muito mais comum na literatura do que a resposta (57 dos 118 estudos contra 20), e as medidas de resposta encontradas são locais, duas delas apenas forenses. Por isso cada técnica traz aqui prevenção e resposta como [mitigações](../mitigations/index.md), ao lado das regras de deteção.

## Limites da revisão

A seleção foi feita por um único revisor, apoiado por uma ferramenta de IA generativa que propunha decisões com uma razão registada, cada uma revista pelo revisor, que corrigiu as que estavam erradas e leu na íntegra todos os estudos incluídos depois do snowballing. A amostra de concordância de 10 % foi decidida por uma segunda instância independente da mesma ferramenta, pelo que o kappa mede a consistência desse processo assistido, não a concordância entre duas pessoas. As expressões de pesquisa nomeiam o ATT&CK e o D3FEND mas não o NIST CSF, a ISO/IEC 27001 ou a NIS2, por isso a lacuna de mapeamento é verificada nos estudos incluídos, não na literatura em geral. Só o IEEE Xplore foi pesquisado pela sua própria interface; as outras três bases foram alcançadas através de índices abertos. O snowballing fechou com 104 textos integrais por triar, por falta de tempo depois dos 118 já incluídos; os 42 avaliados eram os que tinham cópia aberta à mão, pelo que essa parte pende para artigos de acesso aberto. Os 27 estudos incluídos pelo snowballing não trouxeram taxonomia defensiva nem mapeamento para referenciais, mas vêm sobretudo de cópias abertas, por isso fica em aberto se os 104 textos por ler mudam as lacunas; um segundo revisor humano e esses textos são trabalho futuro.

## Referência

Kitchenham, B., & Charters, S. (2007). *Guidelines for performing systematic literature reviews in software engineering* (EBSE Technical Report EBSE-2007-01). Keele University and University of Durham.
