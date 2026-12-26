# Protocolo da Revisão Sistemática da Literatura

**Projeto:** PHLIPPED, referencial purple team para ataques físicos eletrónicos de proximidade
**Autor:** Adriano (_AstroN0T)
**Versão:** 0.1 (rascunho para aprovação), 23/11/2026
**Método:** Kitchenham e Charters (2007), com as adaptações exigidas pelo guia do Seminário e Projeto

## 1. Contexto e objetivo

Os ataques físicos eletrónicos de proximidade ficaram baratos e fáceis de executar. Um dispositivo de bolso como o Flipper Zero clona cartões de acesso e repete sinais sub-GHz. Um cabo ou uma pen com firmware de teclado (BadUSB, Rubber Ducky) injeta comandos em segundos. Uma placa pequena ligada a uma tomada de rede funciona como ponto de entrada remoto dentro da organização. Estes ataques começam fora da rede, em sinais de rádio, cartões e portas físicas, e os referenciais usados pelas equipas de defesa tratam-nos de forma superficial. O MITRE ATT&CK, por exemplo, junta quase tudo numa única técnica (T1200, Hardware Additions).

Para organizar a revisão, este protocolo usa a noção de **camada de entrada**, ou seja, o ponto por onde o ataque entra na organização:

- **Camada 0**: rádio e credenciais físicas. Inclui clonagem de cartões RFID e NFC, ataques de relay, replay sub-GHz e códigos rotativos, sem o atacante tocar na rede.
- **Camada 1**: ligação física. Inclui dispositivos USB maliciosos (HID, injeção de teclas), implantes de rede, pontos de acesso falsos instalados no local e cabos maliciosos.

O objetivo da revisão é caracterizar o estado da arte técnico sobre estes ataques do ponto de vista de quem defende uma organização. Interessa saber como são classificados, como são detetados e com que telemetria, que contramedidas existem e como foram avaliadas, e em que medida estão ligados a referenciais como ATT&CK, D3FEND, NIST CSF 2.0, ISO/IEC 27001 e NIS2. Daqui sai a lacuna que o artefacto PHLIPPED vem preencher. O guia exige, na Via B, que a revisão cubra as soluções existentes, as suas limitações e as métricas de avaliação usadas na literatura. As três questões abaixo cobrem esses três pontos.

O trabalho exploratório anterior (os repositórios de junho de 2026 e a versão alfa do referencial) serviu apenas para delimitar o domínio e formular estas questões. Não é resultado da revisão nem a substitui.

## 2. Questões de investigação

**QI1. Que ataques físicos eletrónicos de proximidade contra organizações estão documentados na literatura, e como são classificados?**
Motivação: um referencial precisa de uma taxonomia sustentada. É preciso saber que classes de ataque a literatura reconhece nas camadas 0 e 1, que taxonomias ou modelos de ameaça já existem e onde falham, por exemplo por cobrirem uma só classe de ataque ou por adotarem a perspetiva do fabricante do dispositivo e não a de quem defende o espaço.

**QI2. Que técnicas e fontes de telemetria foram propostas para detetar estes ataques, e como foi avaliada a sua eficácia?**
Motivação: a deteção é o núcleo da componente purple team. Interessa saber que sinais são usados (registos de controlo de acesso físico, eventos USB e HID no posto, DHCP e NAC, monitorização de rádio), com que métodos, que métricas de avaliação são reportadas (taxa de deteção, falsos positivos, latência) e se a avaliação foi feita em laboratório, em ambiente real ou apenas em simulação. Isto alimenta diretamente o método de validação do projeto.

**QI3. Que contramedidas de prevenção e resposta são propostas, e em que medida estão mapeadas para referenciais de segurança e conformidade?**
Motivação: a contribuição que se pretende do PHLIPPED é a ligação entre ataque, deteção, contramedida e obrigação de conformidade. É preciso confirmar se a literatura já faz este mapeamento (ATT&CK, D3FEND, NIST CSF 2.0, ISO/IEC 27001, NIS2) para ataques das camadas 0 e 1, ou se o faz apenas para ataques lógicos ou para sistemas ciberfísicos industriais.

## 3. Bases de dados

Pesquisam-se quatro bases, o mínimo exigido:

| Base | Justificação |
|---|---|
| Scopus | Maior cobertura multidisciplinar com revisão por pares. Indexa revistas da Elsevier (ScienceDirect) e da Springer, o que evita pesquisar essas duas plataformas em separado. |
| IEEE Xplore | Principal fonte para segurança de hardware, sistemas sem fios, RFID e NFC, e deteção de intrusões. |
| ACM Digital Library | Conferências centrais de segurança (CCS, AsiaCCS, WiSec, ACSAC) onde aparece trabalho sobre USB e HID. |
| Web of Science | Segunda base multidisciplinar, para controlo de cobertura e deteção de lacunas da Scopus. |

O ScienceDirect fica de fora como base autónoma porque limita cada campo a oito operadores booleanos, o que obrigaria a partir a string em muitas pesquisas. O seu conteúdo é coberto pela Scopus.

**Fontes complementares (literatura cinzenta),** sempre identificadas como tal e nunca em substituição de estudos com revisão por pares: MITRE ATT&CK e D3FEND, publicações NIST (CSF 2.0, SP 800-53), relatórios ENISA e alertas CISA. Servem para contextualizar e para o mapeamento da QI3, e não entram na contagem de estudos primários.

**Snowballing:** sobre os estudos incluídos no crivo 3 faz-se uma ronda de snowballing para trás e para a frente (Wohlin, 2014). Os estudos assim encontrados passam pelos mesmos crivos e ficam registados numa linha própria do quadro de contagem.

## 4. Strings de pesquisa

A string tem dois blocos. O bloco A descreve o ataque, por classe. O bloco D descreve a perspetiva defensiva.

**Bloco A (ataque):**
```
"keystroke injection" OR BadUSB OR "HID attack" OR "malicious USB" OR "USB-based attack" OR "rubber ducky"
OR "RFID cloning" OR "NFC relay" OR "card cloning" OR "badge cloning" OR "access card"
OR "Flipper Zero" OR "sub-GHz" OR "rolling code" OR "keyless entry" OR RollJam
OR "rogue device" OR "drop device" OR "hardware implant" OR "rogue access point" OR "hardware addition" OR "network implant" OR "malicious cable"
OR "physical access attack" OR "close access" OR "physical penetration test" OR "physical security assessment"
```

**Bloco D (defesa):**
```
detect* OR defen?e OR mitigat* OR countermeasure* OR prevent* OR monitor*
```

**String S1 (QI1, QI2):** `(A) AND (D)`
**String S1b (relay em camada 0):** `("relay attack" AND (RFID OR NFC)) AND (D)`
**String S1c (sistemas de controlo de acesso físico):** `("physical access control" AND (attack OR spoofing OR cloning)) AND (D)`
**String S2 (QI3, mapeamentos):** `("ATT&CK" OR D3FEND OR "purple team") AND (physical OR hardware OR RFID OR NFC OR USB)`

Filtros comuns: publicação entre 2021 e 2026, tipo artigo de revista ou de conferência, língua inglesa, portuguesa ou espanhola.

### 4.1 Sintaxe por base

**Scopus** (pesquisa avançada):
```
TITLE-ABS-KEY( <A> ) AND TITLE-ABS-KEY( <D> )
AND PUBYEAR > 2020 AND ( DOCTYPE(ar) OR DOCTYPE(cp) )
AND ( LANGUAGE(english) OR LANGUAGE(portuguese) OR LANGUAGE(spanish) )
```
S1b, S1c e S2 seguem o mesmo molde, com o respetivo bloco dentro de `TITLE-ABS-KEY`.

**IEEE Xplore** (Command Search, campo "All Metadata", filtro de anos 2021 a 2026 no painel lateral):
```
("All Metadata": <A>) AND ("All Metadata": <D>)
```
Se o Xplore recusar a string por excesso de termos, o bloco A divide-se pelas quatro classes (USB e HID, RFID e NFC, sub-GHz, implantes e acesso físico), uma pesquisa por classe, e os resultados juntam-se antes do crivo 1. A divisão fica registada como desvio.

**ACM Digital Library** (Advanced Search, "Search within: Abstract", intervalo 2021 a 2026):
```
[[Abstract: "keystroke injection"] OR [Abstract: badusb] OR ... ] AND [[Abstract: detect*] OR [Abstract: defen*] OR ... ]
```
A ACM não aceita parêntesis livres. Cada termo dos blocos A e D vai num par de colchetes `[Abstract: termo]`.

**Web of Science** (Advanced Search, Core Collection):
```
TS=( <A> ) AND TS=( <D> ) AND PY=(2021-2026) AND DT=(Article OR Proceedings Paper)
AND LA=(English OR Portuguese OR Spanish)
```

Cada pesquisa fica registada com data, string exata, número de resultados e exportação (RIS ou CSV), guardada em `slr/exportacoes/<base>_<data>`.

### 4.2 Calibração (piloto)

As strings foram calibradas a 23/11/2026 no OpenAlex, um índice aberto que cobre parcialmente as quatro bases. Não substitui nenhuma das bases oficiais e não entra no quadro de contagem final. Resultados do piloto: S1 com 283 registos, S1b com 11, S1c com 13 e S2 com 89, num total de 393 registos e 390 únicos. O crivo 1 de teste manteve 102. Os detalhes estão em `slr/piloto/`.

Lições do piloto:
- "keyless entry" e RollJam foram acrescentados depois do piloto, ao alargar o âmbito a RKE e PKES. Ainda não foram calibrados.
- "sub-GHz" sozinho traz muito ruído de física e astronomia, mas fica na string porque o crivo 1 o remove com facilidade.
- S2 traz sobretudo trabalho sobre sistemas ciberfísicos industriais e marítimos. Isso confirma, à partida, a lacuna da QI3.
- Uma parte relevante dos resultados são pré-publicações e revistas sem revisão por pares, que as bases oficiais filtram.

## 5. Critérios de inclusão e exclusão

| Inclusão | Exclusão |
|---|---|
| I1. Publicação com revisão por pares, em revista ou conferência | E1. Resumos alargados, pósteres, apresentações sem texto integral, pré-publicações sem revisão |
| I2. Publicada entre 2021 e 2026, ou obra seminal justificada | E2. Fora do período sem justificação de relevância |
| I3. Escrita em inglês, português ou espanhol | E3. Noutras línguas, sem tradução verificável |
| I4. Responde, total ou parcialmente, a pelo menos uma QI | E4. Fora do domínio. Por exemplo: segurança de pagamentos com cartão sem componente de acesso físico; autenticação biométrica; ataques puramente lógicos; segurança interna do dispositivo na perspetiva do fabricante, sem cenário de dispositivo hostil contra uma organização |
| I5. Texto integral acessível | E5. Duplicados ou versões preliminares de um estudo já incluído (fica a versão mais completa) |
| | E6. Segurança interna do veículo (barramento CAN, telemática, ECU) |

Delimitação:
- **Sistemas de entrada sem chave (RKE e PKES) entram.** Os mecanismos atacados, replay sub-GHz, códigos rotativos (RollJam) e relay, são os mesmos de portões, barreiras de parque, cais de carga e frotas da organização, e é aqui que está a maior parte da literatura sobre sub-GHz. Na extração regista-se o alvo original (veículo ou acesso fixo) e se a contramedida se transpõe para acesso fixo.
- **Pontos de acesso falsos e implantes Wi-Fi entram.** São dispositivos físicos levados ou instalados no local, ou seja, camada 1. Entram também gémeos maliciosos (evil twin) que exijam presença física.
- **A segurança Wi-Fi genérica fica de fora:** cifra, autenticação WPA, desempenho de IDS sem dispositivo hostil no local.

**Obras seminais** admitidas fora do período, com justificação no relatório: Kitchenham e Charters (2007) para o método, Nohl et al. (2014) sobre BadUSB e Tian et al. (2018) sobre o panorama de ataques USB. Esta lista só cresce com justificação escrita.

## 6. Avaliação da qualidade

Cada estudo que passe o crivo 3 é pontuado em 0, 0,5 ou 1 em cada critério. Estudos abaixo de 2,5 em 5 (50 %) são excluídos, com o motivo registado.

| # | Critério |
|---|---|
| Q1 | Os objetivos do estudo estão claramente enunciados. |
| Q2 | O contexto e o sistema em análise estão descritos (ataque, dispositivo, ambiente). |
| Q3 | A metodologia está descrita e é replicável. |
| Q4 | Os resultados são apresentados com dados de suporte. |
| Q5 | As limitações e ameaças à validade são discutidas. |

## 7. Formulário de extração

Os oito campos do guia, com subcampos próprios do domínio para tornar a síntese comparável:

| Campo | Conteúdo |
|---|---|
| Identificação | Autores, ano, título, publicação, tipo de estudo (proposta, avaliação, survey, estudo de caso) |
| Contexto | Setor, dimensão da organização, país ou região, tecnologia. Subcampos: camada de entrada (0 ou 1), classe de ataque, dispositivo usado |
| Objetivo | Problema que o estudo aborda |
| Método | Abordagem e instrumentos. Subcampo: ambiente de avaliação (laboratório, real, simulação) |
| Contributo | Modelo, taxonomia, técnica ou ferramenta proposta. Subcampos: fase (prevenir, detetar, responder), fonte de telemetria usada |
| Resultados | Evidência e métricas (taxa de deteção, precisão, falsos positivos, latência, custo) |
| Limitações | Limitações declaradas pelos autores |
| Relevância | QI a que responde, nota de qualidade, mapeamento para ATT&CK, D3FEND, NIST CSF, ISO 27001 ou NIS2 (sim ou não, e qual) |

A extração faz-se numa folha única (`slr/extracao.csv`), uma linha por estudo.

## 8. Processo de seleção

1. **Crivo 1, por título:** remoção de duplicados entre bases (DOI e título normalizado) e de resultados claramente fora do domínio. Em caso de dúvida, o estudo passa.
2. **Crivo 2, por resumo e palavras-chave:** aplicação de I1 a I5 e E1 a E6.
3. **Crivo 3, por texto integral:** leitura completa, avaliação da qualidade e decisão final.

O projeto é individual, por isso não há segundo revisor. Para reduzir a subjetividade, repete-se o crivo 2 sobre uma amostra aleatória de 10 % dos registos, pelo menos uma semana depois, e reporta-se a concordância entre as duas passagens.

Quadro de contagem (preenchido na condução):

| Etapa | Scopus | IEEE Xplore | ACM DL | WoS | Snowballing | Total |
|---|---|---|---|---|---|---|
| Identificados | | | | | | |
| Removidos por duplicação | | | | | | |
| Excluídos no crivo 1 | | | | | | |
| Excluídos no crivo 2 | | | | | | |
| Excluídos no crivo 3 (qualidade ou texto) | | | | | | |
| **Incluídos** | | | | | | |

## 9. Estratégia de síntese

A síntese organiza-se por QI e por tema, não estudo a estudo:

- **QI1:** matriz de classes de ataque por camada de entrada, com a lista das taxonomias existentes e do que cada uma cobre e deixa de fora.
- **QI2:** quadro de abordagens de deteção agrupadas por fonte de telemetria, com o ambiente de avaliação e as métricas reportadas. Assinala-se quantos estudos avaliam fora de simulação.
- **QI3:** quadro de contramedidas por fase (prevenir, detetar, responder), com uma coluna por referencial (ATT&CK, D3FEND, NIST CSF 2.0, ISO 27001, NIS2) a indicar se o mapeamento existe.
- **Quadro comparativo** dos principais contributos e **identificação explícita da lacuna**, ligada aos objetivos do PHLIPPED.
- **Ameaças à validade:** viés de seleção (revisor único, mitigado pela repetição a 10 %), viés de publicação (resultados negativos raramente publicados), cobertura das bases (trabalho de praticantes publicado fora da academia, mitigado pela literatura cinzenta identificada) e subjetividade da extração (formulário fixo).

## 10. Riscos e desvios previstos

- **Volume abaixo de 25 estudos.** O piloto sugere um domínio pequeno em literatura revista por pares. Se as bases oficiais, depois do snowballing, ficarem abaixo de 25 estudos primários, o relatório inclui a justificação escrita sobre a maturidade do domínio prevista no guia, em vez de alargar o âmbito artificialmente.
- **Limites de sintaxe** no IEEE Xplore e na ACM: divisão por classe de ataque, registada como desvio.
- Qualquer alteração ao protocolo depois da aprovação fica registada com data e motivo num anexo de desvios.

## Referências

Kitchenham, B., & Charters, S. (2007). *Guidelines for performing systematic literature reviews in software engineering* (EBSE Technical Report EBSE-2007-01). Keele University e University of Durham.

Nohl, K., Krißler, S., & Lell, J. (2014). BadUSB: On accessories that turn evil. *Black Hat USA*.

Tian, J., Scaife, N., Kumar, D., Bailey, M., Bates, A., & Butler, K. (2018). SoK: "Plug & pray" today. Understanding USB insecurity in versions 1 through C. *2018 IEEE Symposium on Security and Privacy*, 1032-1047.

Wohlin, C. (2014). Guidelines for snowballing in systematic literature studies and a replication in software engineering. *Proceedings of the 18th International Conference on Evaluation and Assessment in Software Engineering*, 1-10.
