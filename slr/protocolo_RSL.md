# Protocolo da Revisão Sistemática da Literatura

**Projeto:** PHLIPPED, referencial purple team para ataques físicos eletrónicos de proximidade
**Autor:** Adriano (_AstroN0T)
**Versão:** 0.2, 24/11/2026 (v0.1 de 23/11/2026; alterações registadas no §11)
**Método:** Kitchenham e Charters (2007), com as adaptações exigidas pelo guia do Seminário e Projeto

A versão 0.2 é a versão 0.1 mais a alteração A1, fixada a 24/11/2026 antes da pesquisa. O protocolo nunca foi submetido a aprovação (DV4), e o repositório não o data antes de 26/12/2026. As correções de 27/12/2026 vão entre parênteses retos ou ficam registadas no fim do §11. Os únicos vestígios anteriores são datas de ficheiros na pasta de trabalho do autor: a exportação piloto de 23/11/2026 (14:35) e as exportações das bases de 24/11/2026 (cerca das 20:28). Uma cópia pode alterar estas datas, por isso apoiam a ordem dos acontecimentos mas não a provam. Os desvios são numerados DV1 a DV11 para os distinguir das decisões de desenho D1 a D11 (`docs/decisions.md`).

## 1. Contexto e objetivo

Os ataques físicos eletrónicos de proximidade ficaram baratos e fáceis de executar. Um dispositivo de bolso como o Flipper Zero clona cartões de acesso e repete sinais sub-GHz. Um cabo ou uma pen com firmware de teclado (BadUSB, Rubber Ducky) injeta comandos em segundos. Uma placa pequena ligada a uma tomada de rede funciona como ponto de entrada remoto dentro da organização. Estes ataques começam fora da rede, em sinais de rádio, cartões e portas físicas, e os referenciais usados pelas equipas de defesa tratam-nos de forma superficial. O MITRE ATT&CK, por exemplo, junta quase tudo numa única técnica (T1200, Hardware Additions).

Para organizar a revisão, este protocolo usa a noção de **camada de entrada**, ou seja, o ponto por onde o ataque entra na organização:

- **Camada 0**: rádio e credenciais físicas. Inclui clonagem de cartões RFID e NFC, ataques de relay, replay sub-GHz e códigos rotativos, sem o atacante tocar na rede.
- **Camada 1**: ligação física. Inclui dispositivos USB maliciosos (HID, injeção de teclas), implantes de rede, pontos de acesso falsos instalados no local e cabos maliciosos.

O objetivo da revisão é caracterizar o estado da arte técnico sobre estes ataques do ponto de vista de quem defende uma organização. Interessa saber como são classificados, como são detetados e com que telemetria, que contramedidas existem e como foram avaliadas, e em que medida estão ligados a referenciais como ATT&CK, D3FEND, NIST CSF 2.0, ISO/IEC 27001 e NIS2. Daqui sai a lacuna que o artefacto PHLIPPED vem preencher. O guia exige, na Via B, que a revisão cubra as soluções existentes, as suas limitações e as métricas de avaliação usadas na literatura. As três questões abaixo cobrem esses três pontos.

O trabalho exploratório anterior (os repositórios de junho de 2026 e a versão alfa do referencial) serviu apenas para delimitar o domínio e formular estas questões. Não é resultado da revisão nem a substitui.

[Correção, 27/12/2026: o ATT&CK tem também T1557.004 Evil Twin e T1669 Wi-Fi Networks para Wi-Fi falsa ou acedida; ver a nota de alterações no fim do §11. O desenho da revisão não mudou.]

## 2. Questões de investigação

**QI1. Que ataques físicos eletrónicos de proximidade contra organizações estão documentados na literatura, e como são classificados?**
Motivação: um referencial precisa de uma taxonomia sustentada. É preciso saber que classes de ataque a literatura reconhece nas camadas 0 e 1, que taxonomias ou modelos de ameaça já existem e onde falham, por exemplo por cobrirem uma só classe de ataque ou por adotarem a perspetiva do fabricante do dispositivo e não a de quem defende o espaço.

**QI2. Que técnicas e fontes de telemetria foram propostas para detetar estes ataques, e como foi avaliada a sua eficácia?**
Motivação: a deteção é o núcleo da componente purple team. Interessa saber que sinais são usados (registos de controlo de acesso físico, eventos USB e HID no posto, DHCP e NAC, monitorização de rádio), com que métodos, que métricas de avaliação são reportadas (taxa de deteção, falsos positivos, latência) e se a avaliação foi feita em laboratório, em ambiente real ou apenas em simulação. Isto alimenta diretamente o método de validação do projeto.

**QI3. Que contramedidas de prevenção e resposta são propostas, e em que medida estão mapeadas para referenciais de segurança e conformidade?**
Motivação: a contribuição que se pretende do PHLIPPED é a ligação entre ataque, deteção, contramedida e obrigação de conformidade. É preciso confirmar se a literatura já faz este mapeamento (ATT&CK, D3FEND, NIST CSF 2.0, ISO/IEC 27001, NIS2) para ataques das camadas 0 e 1, ou se o faz apenas para ataques lógicos ou para sistemas ciberfísicos industriais.

## 3. Bases de dados

Pesquisam-se quatro bases da lista do guia, todas plataformas de editor com pesquisa pública por metadados, o que torna a pesquisa repetível por qualquer leitor sem acesso institucional:

| Base | Justificação |
|---|---|
| IEEE Xplore | Principal fonte para segurança de hardware, sistemas sem fios, RFID e NFC, e deteção de intrusões. |
| ACM Digital Library | Conferências centrais de segurança (CCS, AsiaCCS, WiSec, ACSAC) onde aparece trabalho sobre USB e HID. |
| SpringerLink | Revistas e atas de segurança aplicada e IoT (por exemplo, International Journal of Information Security, LNCS). |
| ScienceDirect | Revistas de referência em segurança (Computers & Security, Journal of Information Security and Applications). |

A Scopus e a Web of Science ficam como verificação de cobertura, a correr com acesso institucional se houver tempo. O ScienceDirect limita cada campo a oito operadores booleanos, por isso a string é dividida por classe de ataque nessa base (§4.1).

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

**SpringerLink** (pesquisa avançada, "with all/exact phrase/at least one", filtro 2021 a 2026, tipos Article e Conference paper). A SpringerLink pesquisa o texto integral, por isso o bloco D é aplicado depois, no crivo 1, a título e resumo. Exportação em CSV pela própria página de resultados.

**ScienceDirect** (Advanced search, campo "Title, abstract or author-specified keywords", 2021 a 2026, tipos Research articles e Review articles). Como cada campo aceita no máximo oito operadores, o bloco A é partido nas quatro classes de ataque, com o bloco D reduzido a `detection OR defense OR mitigation OR countermeasure`. Os resultados juntam-se antes do crivo 1.

**Scopus e Web of Science** (verificação de cobertura, opcional): sintaxe acima.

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

**Obras seminais** admitidas fora do período, com justificação no relatório: Kitchenham e Charters (2007) para o método, Nohl et al. (2014) sobre BadUSB e Tian et al. (2018) sobre a insegurança do USB. Esta lista só cresce com justificação escrita.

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
- Qualquer alteração ao protocolo depois do início da pesquisa fica registada com data e motivo num anexo de desvios.

## 11. Registo de alterações e desvios

| # | Data | Alteração ou desvio | Motivo | Efeito |
|---|---|---|---|---|
| A1 | 24/11/2026 | Bases passam de Scopus, IEEE Xplore, ACM DL e WoS para IEEE Xplore, ACM DL, SpringerLink e ScienceDirect. | A Scopus e a WoS não estão cobertas pelo acesso de que o autor dispõe; as quatro novas estão na lista do guia e são repetíveis por terceiros. | Nenhum na estratégia; Scopus e WoS passam a verificação de cobertura. |
| A2 | 23/11/2026 | Já na versão 0.1, listada por completude: âmbito alargado a sistemas de entrada sem chave (RKE e PKES); termos "keyless entry" e RollJam acrescentados ao bloco A; E6 limitado a segurança interna do veículo. | A maior parte da literatura sobre replay sub-GHz e relay estuda veículos, e os mecanismos são os mesmos de portões e barreiras. | Mais registos na classe sub-GHz/RKE. |
| DV1 | 24/11/2026 | IEEE Xplore pesquisado na interface nativa. ACM DL, SpringerLink e ScienceDirect bloqueiam consultas automatizadas, por isso foram pesquisados de forma provisória através de índices abertos (Semantic Scholar e OpenAlex), filtrando pelo prefixo DOI ou pelo editor de cada base. | Proteção anti-robô nas três plataformas; repetir as strings à mão em cada interface não coube no tempo. | Cobertura provavelmente inferior nestas três bases; a pesquisa nativa no navegador é repetida antes da versão final e as diferenças são registadas aqui. Atualização 04/12/2026: não repetida no âmbito do projeto, fica como trabalho futuro (secção 7.3 do relatório). |
| DV2 | 24/11/2026 | A repetição do crivo 2 sobre 10 % dos registos (por título e resumo, pelo que cobre também decisões do crivo 1) foi feita por uma segunda instância independente da ferramenta de IA usada no apoio à seleção (ver a declaração de uso de ferramentas de IA no relatório), sem acesso às decisões da primeira, em vez de uma segunda passagem do mesmo revisor uma semana depois. | A repetição cega pelo próprio autor não foi feita dentro do prazo; uma instância independente dá, em vez dela, uma segunda decisão cega. Mede a consistência do processo assistido sobre a mesma amostra; não substitui a concordância entre dois revisores humanos. | Concordância reportada com kappa de Cohen, com esta ressalva. |
| DV3 | 24/11/2026 | O crivo 3 decorre em duas fases: estudos com texto integral em acesso aberto são decididos já; os restantes ficam "pendentes" com avaliação provisória pelo resumo até o PDF ser obtido por acesso institucional. | O critério I5 exige texto integral acessível; o acesso institucional não estava disponível no momento. | O número final de incluídos só fica fechado quando todos os pendentes forem lidos. Atualização 25/11/2026: o acesso aos textos integrais dos editores ficou disponível e os textos pendentes foram obtidos por esse acesso ou por cópia aberta (DV7); não cobre a Scopus nem a WoS. |
| DV4 | 24/11/2026 | O protocolo foi fixado pelo autor antes da pesquisa exaustiva e nunca foi submetido a aprovação. | A submissão não foi possível, por razões alheias ao autor. | A versão 0.2 foi fixada antes da pesquisa; todas as alterações posteriores ficam registadas aqui com data. Registado depois de 25/11. |
| DV5 | 25/11/2026 | R348, R350, R365 e R380 (SpringerLink) dados como não obtidos: sem cópia pelo acesso institucional, sem cópia em acesso aberto (OpenAlex, arXiv, ResearchGate sem texto integral). R369 chegou a estar nesta lista e foi obtido no mesmo dia. Para R350 (Anti-Clone) foi encontrado ACD (Sensors, 2020) do mesmo grupo, mas não entra como substituto: está fora da janela 2021 a 2026 e não foi devolvido pela pesquisa; a linha de trabalho do grupo fica representada por R341. | O critério I5 exige texto integral acessível. | Excluídos por I5 no crivo 3, contados à parte como "não obtidos" no quadro de contagem e no fluxograma PRISMA. |
| DV6 | 25/11/2026 | R339 (versão de conferência de USB-GATE, ACM DL), excluído no crivo 2 por E5 a favor de R365, é reintegrado e passa ao crivo 3. | Com R365 não obtido (DV5), E5 deixaria o trabalho sem nenhuma versão na revisão; E5 manda ficar a versão mais completa disponível. | Contagem do crivo 2 corrigida (ACM DL 10 → 9 excluídos); R339 entra nos pendentes de texto integral. |
| DV7 | 25/11/2026 | Crivo 3 concluído sobre os 104 registos das bases pendentes, todos menos R077 com o texto integral que o autor obteve a 25/11 por acesso institucional ou cópia aberta: 78 incluídos. Dos 28 registos decididos a 24/11, 13 foram incluídos e 2 excluídos pelo texto integral, quatro foram registados como não obtidos a 25/11 (DV5) e nove exclusões claras (sete E4, uma E1, uma E5) foram decididas pelo resumo completo em vez de ficarem pendentes, ao contrário de DV3 (cláusula acrescentada a 26/12/2026): 91 incluídos no total. R077 (IEEE Xplore) excluído por I5: o PDF e os metadados do editor associados ao DOI correspondem a outro artigo (SenseAR), pelo que o texto do estudo com aquele título não está acessível. | Erro de metadados do editor, verificado no texto obtido. | R077 contado como "não obtido"; o número de incluídos (91) fica acima da referência de 25 a 40 do guia, que só exige justificação para valores inferiores. |
| DV8 | 30/11/2026 | Snowballing (uma ronda para trás e para a frente) feito sobre o grafo de citações do OpenAlex, que resolveu 90 dos 91 incluídos: 2039 registos, 794 depois dos filtros de janela, tipo e duplicados, 146 para texto integral. Os crivos 1 e 2 e o crivo 3 dos textos obtidos foram apoiados por instâncias da ferramenta de IA, como nos desvios DV2 e DV3. S531 excluído por E1 por decisão do revisor principal (revista sem revisão por pares verificável). | As bases não dão acesso automatizado às listas de referências e citações; o OpenAlex é aberto e reprodutível. | Cobertura do snowballing limitada pela do OpenAlex. |
| DV9 | 04/12/2026 | Snowballing fechado com 42 dos 146 relatórios avaliados (27 incluídos). Os restantes 104 não passaram pelo crivo 3 e ficam listados em `slr/snowball/PDFS_A_OBTER_snowball.md`. | Com 118 incluídos, a revisão fica cerca de três vezes acima da referência de 25 a 40 do guia; os 27 incluídos do snowballing não trouxeram taxonomia defensiva nem mapeamento a frameworks, pelo que não alteraram as lacunas da secção 2.6 (os 104 continuam por ler); ler mais 104 textos integrais não cabia no calendário de entrega. | Os 104 contam à parte como "não triados", não como excluídos; a sua triagem fica como trabalho futuro (secção 7.3 do relatório). Cobertura do snowballing parcial, ameaça declarada na secção 2.7. |
| DV10 | 26/12/2026 | Síntese da QI3: a tabela prevista de contramedidas por fase, com uma coluna por referencial, é substituída pela Tabela 2.3 (estudos que referem um referencial) e pela Tabela F.11 (prevenção por classe de ataque). Registado a 26/12; a alteração foi feita quando a síntese foi escrita. | Nenhum estudo incluído mapeia estes ataques para D3FEND, NIST CSF, ISO/IEC 27001 ou NIS2, pelo que essas colunas ficariam vazias. | Nenhum nos resultados; a lacuna fica descrita na secção 2.4.3 do relatório. |
| DV11 | 26/12/2026 | Pesquisa dirigida à lacuna de mapeamento, acrescentada a 26/12/2026: uma string para NIST CSF, ISO/IEC 27001 e NIS2 com termos de ataque físico, corrida na interface web pública do IEEE Xplore para 2021 a 2026, com os mesmos critérios e crivos. 273 registos: 4 duplicados de registos existentes, 248 excluídos no crivo 1, 19 no crivo 2, 2 não obtidos (sem cópia aberta), nenhum incluído. Decisões em `slr/conducao/dv11_decisoes.csv`. | As strings originais não nomeavam estes referenciais, pelo que a terceira lacuna assentava apenas nos estudos incluídos. | A lacuna mantém-se também perante uma pesquisa que nomeia os referenciais, numa base; as outras três e os dois registos por avaliar ficam em aberto. |

Em 26/12/2026, A1, A2 (data e primeira oração), DV1, DV2, DV4, DV5, DV7, DV8 e DV9 foram reescritos, a atualização de DV3 foi acrescentada, DV10 e DV11 foram registados, os desvios foram renumerados de D para DV e o efeito de DV8 foi encurtado. A pasta `slr/` foi publicada pela primeira vez a 26/12/2026 (commit a5ac2b1); antes disso o registo estava nos ficheiros de trabalho do autor, disponíveis a pedido. Em 27/12/2026, foi acrescentada no fim do §1 uma correção entre parênteses retos sobre a cobertura do ATT&CK (T1557.004 e T1669), mantendo o resto do texto como foi fixado, a linha das obras seminais foi reformulada e DV4 e DV11 deixaram de referir o docente e uma revisão; o desenho da revisão não mudou.

## 12. Cronograma

| Semana | Tarefa |
|---|---|
| 23 a 29/11/2026 | Protocolo, pesquisa nas quatro bases, crivos 1 e 2, crivo 3 dos estudos em acesso aberto |
| 30/11 a 06/12/2026 | Obtenção dos PDFs pendentes, crivo 3 completo, avaliação da qualidade, extração, snowballing |
| 07 a 13/12/2026 | Síntese por QI e redação do capítulo da revisão |

Trabalho individual, sem distribuição de tarefas.

## Referências

Kitchenham, B., & Charters, S. (2007). *Guidelines for performing systematic literature reviews in software engineering* (EBSE Technical Report EBSE-2007-01). Keele University e University of Durham.

Nohl, K., Krißler, S., & Lell, J. (2014). BadUSB: On accessories that turn evil. *Black Hat USA*.

Tian, J., Scaife, N., Kumar, D., Bailey, M., Bates, A., & Butler, K. (2018). SoK: "Plug & pray" today. Understanding USB insecurity in versions 1 through C. *2018 IEEE Symposium on Security and Privacy*, 1032-1047.

Wohlin, C. (2014). Guidelines for snowballing in systematic literature studies and a replication in software engineering. *Proceedings of the 18th International Conference on Evaluation and Assessment in Software Engineering*, 1-10.
