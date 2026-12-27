# Sobre o PHLIPPED

O PHLIPPED é um framework defensivo para ataques eletrónicos físicos: a classe
de intrusões que usa rádios e implantes baratos de bolso, como um Flipper Zero a
clonar um cartão, um cabo USB malicioso a escrever comandos num posto trancado,
ou um Raspberry Pi largado a comunicar para fora a partir de dentro da rede.
A maioria das ferramentas de segurança assume que o atacante é remoto; o
PHLIPPED assume que ele entrou pela porta.

## Partes e estado

O framework tem cinco partes: um catálogo de ameaças, um método de avaliação,
uma camada de deteção, um guia de reforço e uma implementação de referência. A
página de [arquitetura](start/architecture.md) descreve cada uma e como se
ligam.

Esta é a versão 0.3.0. Já existe: dez técnicas em cinco táticas provisórias,
oito fontes de dados, quatro deteções, dezoito mitigações, dez itens de
avaliação e 97 mapeamentos (ATT&CK e D3FEND por técnica; NIST CSF 2.0, ISO/IEC
27001 e NIS2 por mitigação), um exemplo completo sobre clonagem de cartões e um
laboratório em que as quatro regras disparam nas amostras de ataque e ficam
caladas nas benignas. A regra de injeção HID foi também testada em hardware
real.

Trabalho futuro: deteções para as outras seis técnicas; impressão digital de RF
para a PHL-D-004 com um sensor SDR real; validação no terreno de cada regra com
uma semana de tráfego real consentido; revisão independente dos mapeamentos;
pesos da PSPS derivados da severidade das técnicas e dos controlos mapeados em
vez de definidos à mão; e versões Sigma geradas a partir da lógica de cada
deteção.

## Como as peças encaixam

```
ameaças  ->  phlipped.json  ->  este site (o que são os ataques)
                            ->  pontuação de avaliação (quão exposto está)
indicadores  ->  regras de deteção (como o apanhar)
             ->  correção (como o fechar)
```

Comece pelo [exemplo completo](worked-thread.md) para ver o ciclo inteiro num
ataque, e depois explore o [catálogo](techniques/index.md).

## Código

[github.com/phlipped-fw/phlipped](https://github.com/phlipped-fw/phlipped)

## Licença

MIT.
