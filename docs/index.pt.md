---
title: PHLIPPED
hide:
  - navigation
  - toc
---

<div class="phl-hero" markdown>

# PHLIPPED

<p class="phl-expand">Physical Layered Intrusion Prevention, Protection and Evaluation Defense</p>

<p class="phl-tagline">Um framework aberto de purple team contra os ataques eletrónicos físicos que hardware de bolso barato, como o Flipper Zero, tornou banais: clonagem de cartões, injeção de teclas, dispositivos largados na rede e rádios falsos. Para cada ataque regista como funciona, como o detetar, como o travar e que controlo de conformidade isso cumpre.</p>

[Ver um ataque do princípio ao fim](worked-thread.md){ .md-button .md-button--primary }
[Explorar o catálogo](techniques/index.md){ .md-button }
[Avaliar o seu local](assessment.md){ .md-button }

</div>

<div class="phl-stats" markdown>
<div><strong>10</strong><span>técnicas</span></div>
<div><strong>4</strong><span>deteções validadas</span></div>
<div><strong>18</strong><span>mitigações</span></div>
<div><strong>97</strong><span>mapeamentos</span></div>
<div><strong>10</strong><span>itens de avaliação</span></div>
</div>

## Como as peças encaixam

<div class="phl-flow" markdown>
<div><strong>Ataque</strong><small>entra pela camada 0 (rádio, credenciais físicas) ou pela camada 1 (a ligação física)</small></div>
<span>→</span>
<div><strong>Deteção</strong><small>regras Wazuh sobre telemetria de controlo de acessos, rede, posto de trabalho e rádio</small></div>
<span>→</span>
<div><strong>Mitigação</strong><small>medidas de prevenção e de resposta</small></div>
<span>→</span>
<div><strong>Conformidade</strong><small>ISO/IEC 27001 Anexo A, NIS2 art. 21.º, n.º 2, NIST CSF 2.0</small></div>
</div>

Cada técnica regista o lado do atacante e o lado do defensor em três fases: prevenir, detetar e responder. As técnicas mapeiam para o MITRE ATT&CK e o MITRE D3FEND quando existe uma entrada; quatro técnicas da camada 0 não têm nenhuma, o que faz parte da lacuna a que o PHLIPPED responde.

O conteúdo do catálogo (técnicas, deteções e mitigações) está em inglês; as páginas de enquadramento estão traduzidas.

## Por onde começar

<div class="grid cards phl-audience" markdown>

-   **Primeira visita**

    ---

    Leia a [introdução](start/introduction.md) e depois siga o [exemplo completo](worked-thread.md): um ataque de clonagem de cartão, da ameaça à correção. A página de [investigação](start/research.md) mostra a revisão de literatura por trás.

-   **Defensor ou analista SOC**

    ---

    Explore as [técnicas](techniques/index.md), leve as [deteções](detections/index.md) para o seu gestor Wazuh e use a [matriz de táticas](matrix.md) para ver a cobertura.

-   **Auditor ou responsável de conformidade**

    ---

    Os [mapeamentos](mappings.md) ligam cada mitigação à ISO/IEC 27001, à NIS2 e ao NIST CSF 2.0, com a alínea em que assentam. A [avaliação](assessment.md) transforma o catálogo numa pontuação de postura.

-   **Quem constrói**

    ---

    Tudo é um único conjunto de dados validado no [repositório](https://github.com/phlipped-fw/phlipped). Comece pelo [modelo de dados](data-model.md) e pelo [guia de construção](building.md).

</div>

Esta é a versão 0.3.0, uma primeira versão aberta. A página [sobre](about.md) indica o que está completo e o que é trabalho futuro.
