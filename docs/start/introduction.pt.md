# Introdução

O PHLIPPED é um framework defensivo para os ataques físicos eletrónicos que ficaram baratos e fáceis de fazer quando ferramentas como o Flipper Zero começaram a ser vendidas ao público, a partir de 2022: um rádio de bolso que clona um cartão, um cabo USB que escreve comandos, um pequeno computador deixado ligado a uma tomada de rede.

Os referenciais que a maioria das organizações já usa (NIST CSF 2.0, ISO 27001, CIS Controls, MITRE ATT&CK) tocam a segurança física só de passagem. Dizem para controlar o acesso físico, mas não como um cartão clonado aparece no registo de uma porta, nem que política USB trava um injetor de teclas. O PHLIPPED preenche essa lacuna com deteções concretas, um método de avaliação auditável e orientações de reforço escritas para pequenas e médias organizações sem red team interna.

## O que produz

Cinco partes, todas construídas a partir de um único conjunto de dados validado:

- Um catálogo de técnicas, com a camada de entrada, os pré-requisitos, os observáveis e as fontes de dados de cada ataque.
- Uma avaliação de postura que produz o Physical Security Posture Score (PSPS), de 0 a 100.
- Regras de deteção sobre a telemetria da própria organização, com a lógica guardada em cada deteção e regras Wazuh para um gestor real.
- Um guia de reforço com medidas de prevenção e de resposta, com custo e esforço quando existe um valor com fonte.
- Uma implementação de referência: o comando `phlipped-assess` e um laboratório de deteção que verifica cada regra num gestor Wazuh real.

A [página sobre o projeto](../about.md) dá o estado exato. Para o que o framework cobre e não cobre, leia o [âmbito](scope.md); para como as peças se ligam, a [arquitetura](architecture.md).
