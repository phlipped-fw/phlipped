# O framework em ação: clonar um cartão MIFARE numa PME industrial

Esta página acompanha um ataque por todo o ciclo do PHLIPPED, da ameaça à
correção, para que se perceba o que o framework faz sem ler primeiro nenhuma
das outras páginas. O ataque é a clonagem de cartões, porque quase todos os
escritórios têm cartões e a maioria clona-se em menos de um minuto.

## 0. O cenário

O caso é o que o relatório usa como cenário construído realista, já que o
projeto não tem autorização de uma organização real. O alvo é uma PME
industrial abrangida pela NIS2: uma pequena empresa de produção com cartões de
acesso de 125 kHz e MIFARE Classic, portões do cais de carga abertos por
comandos sub-GHz, postos de trabalho partilhados no chão de fábrica e pouca
separação entre a rede do escritório e a da produção. A equipa de TI é pequena
e não há centro de operações de segurança interno. O utilizador do PHLIPPED é o
responsável de segurança ou um prestador externo contratado para avaliar a
empresa. O percurso mostra o que um desses utilizadores vê para uma técnica, do
princípio ao fim.

## 1. A ameaça

Muitos cartões de acesso desta empresa são MIFARE Classic. Esse chip usa uma
cifra (Crypto1) quebrada publicamente desde 2008. Um atacante com uma
ferramenta de rádio de bolso junto a um leitor legítimo, durante uma
passagem normal de cartão, consegue capturar uma troca, recuperar a chave do
setor do cartão e copiá-lo para um cartão virgem. A cópia abre a porta tal como
o original. A variante "captura junto ao leitor" é a descrita por Garcia et al.
(2009), e não precisa de acesso ativo ao cartão da vítima.

Detalhe completo, hardware e cadeia de ataque: [PHL-T-003](techniques/PHL-T-003.md).

## 2. O que deixa para trás

Um clone não é invisível. Produz sinais que uma organização pode vigiar:

- O mesmo ID de cartão a aparecer em dois leitores demasiado afastados para
  serem alcançados no tempo entre passagens. Um cartão não está em dois sítios
  ao mesmo tempo.
- Uma rajada de leituras falhadas de um ID de cartão e, momentos depois, uma
  entrada bem-sucedida com esse mesmo ID: recuperação da chave, e depois o clone
  a entrar.

Estes são os *indicadores observáveis* da entrada do catálogo. O trabalho do
framework é transformá-los em algo que dispare de facto um alerta.

## 3. A deteção

O PHLIPPED define uma regra de deteção para exatamente este comportamento:
[`PHL-D-003`](https://github.com/phlipped-fw/phlipped/blob/main/data/detections/PHL-D-003.yml).
Corrida sobre o registo de eventos do sistema de controlo de acessos, levanta um
alerta de severidade alta quando o mesmo ID de cartão aparece em leitores
incompatíveis, ou no padrão de leituras falhadas seguidas de entrada descrito
acima. Cada regra de deteção traz o id da ameaça de que defende, para que o
analista que vê o alerta leia o contexto completo com um clique. A regra é
verificada contra eventos sintéticos de controlo de acessos no laboratório do
projeto, onde um gestor Wazuh real confirma que dispara nos dois padrões e fica
calada numa passagem normal de cartão. Ainda não foi afinada num sistema de
controlo de acessos em produção. A regra de injeção HID, `PHL-D-002`, foi
também exercitada de ponta a ponta em hardware real, num posto isolado atacado
por um injetor de teclas de bolso, com os alertas esperados a dispararem menos
de meio segundo depois do evento de processo; a taxa real de falsos positivos
em produção das quatro regras continua a ser trabalho futuro.

## 4. A correção e o fio da conformidade

A deteção ganha tempo; não fecha o buraco. A correção duradoura é abandonar o
MIFARE Classic por um cartão moderno (DESFire EV3 ou Seos) com autenticação
mútua a sério, para que uma troca capturada não revele nada. Até lá, o
procedimento de resposta é revogar qualquer ID de cartão que a regra assinale e
verificar fisicamente quem o usou por último.

No PHLIPPED, tanto a deteção como a correção estão mapeadas para os
referenciais que interessam ao auditor da PME. A mitigação PHL-M-001 (passar
para cartões com autenticação mútua) tem mapeamentos para o NIST CSF 2.0
PR.AA-06 e PR.AA-03, para a ISO/IEC 27001:2022 A.7.2 e A.5.17 e para o
artigo 21.º, n.º 2, alíneas i) e h), da NIS2. A mitigação de monitorização
PHL-M-004 (monitorização sem fios e de pontos de acesso falsos) mapeia para o
CSF DE.CM-01 e para o artigo 21.º, n.º 2, alínea e), da NIS2. O responsável de
segurança pode assim entregar à equipa de conformidade uma linha direta entre
"este é o ataque que podemos sofrer hoje" e "esta é a alínea da NIS2 que nos
obriga a corrigi-lo".

## Porque é que isto importa enquanto framework

Sozinho, "o MIFARE está quebrado" é uma curiosidade. O valor que o PHLIPPED
acrescenta é o ciclo: uma ameaça catalogada, os sinais que produz, uma deteção
que dispara com esses sinais, uma correção priorizada e as alíneas de
conformidade a que responde, tudo com referências cruzadas. A
[avaliação](assessment.md) aplica esta lógica a todas as ameaças do catálogo e
dá à organização uma pontuação de postura única e as suas piores lacunas,
ordenadas. Esta página é esse ciclo mostrado para uma ameaça numa PME realista;
o framework é o mesmo ciclo para todas.
