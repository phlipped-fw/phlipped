# Arquitetura

O PHLIPPED tem cinco partes que dependem umas das outras: um catálogo de técnicas, uma avaliação de postura, regras de deteção, um guia de reforço e uma implementação de referência.

O catálogo de técnicas agrupa os ataques físicos eletrónicos sob um eixo provisório de cinco táticas e regista por onde cada um entra na organização: camada 0 (rádio e credenciais físicas) ou camada 1 (a ligação física). Cada entrada tem um identificador único, pré-requisitos (acesso físico, tempo, hardware, nível de competência de 1 a 5), um mapeamento MITRE ATT&CK, indicadores observáveis, ferramentas conhecidas e uma severidade de base. Pode percorrê-lo no [catálogo](../techniques/index.md).

A avaliação de postura é uma lista de verificação auditável que produz o Physical Security Posture Score (PSPS), de 0 a 100. Está descrita na página de [avaliação](../assessment.md).

As regras de deteção correm sobre a telemetria da própria organização. Cada deteção guarda a sua lógica no objeto, e as regras Wazuh em `rules/` fazem-na disparar num gestor real. São quatro: uma shell lançada pela caixa Executar com uma linha de comandos de payload, para a injeção HID (PHL-D-002); a correlação do controlo de acessos para cartões MIFARE clonados (PHL-D-003); um código de portão sub-GHz enviado por um transmissor desconhecido, para o replay (PHL-D-004); e um prefixo MAC de dispositivo deixado numa VLAN que não é de TI (PHL-D-011). Estão listadas em [deteções](../detections/index.md). A PHL-D-004 recebe de um sensor o veredicto da impressão digital rádio; esse lado do sensor ainda não foi testado num rádio real.

O guia de reforço dá medidas de prevenção e de resposta por ameaça, sob a forma de mitigações; a deteção é trabalho das regras. O custo e o esforço só são registados quando existe um valor com fonte. Ver [reforço](../hardening.md).

A implementação de referência é o comando `phlipped-assess` e o laboratório de deteção: o `lab/validate.py` reproduz amostras positivas e benignas num gestor Wazuh descartável e falha se alguma regra deixar escapar um ataque ou disparar com atividade benigna. Os resultados estão na página de [validação](../evaluation.md).

As cinco partes leem da mesma fonte. Os ficheiros por objeto em `data/` são compilados por um passo de build num único `phlipped.json`, e o site, o comando de avaliação e os testes consomem esse ficheiro. O [modelo de dados](../data-model.md) descreve os objetos e as [decisões](../decisions.md) registam porque têm a forma que têm.
