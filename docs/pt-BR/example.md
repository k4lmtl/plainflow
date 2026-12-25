# O exemplo inteiro, passo a passo

[← Voltar ao início](../../README.pt-BR.md) · [English](../en/example.md)

Este exemplo foi feito para esta página em 25 de dezembro de 2026. O Claude seguiu as skills do plainflow numa pasta nova, e as respostas da pessoa foram escritas para o exemplo. As telas, os arquivos e os testes são reais e estão todos em [examples/conta-da-viagem](../../examples/conta-da-viagem). As mensagens abaixo estão encurtadas.

## 1. O pedido

> Quero um site para dividir as contas da viagem com meus amigos. Um deles só fala inglês. Use o plainflow.

É um projeto novo, então o plainflow faz o caminho inteiro: entender e planejar; construir parte por parte, conferindo e salvando cada uma; depois revisar e publicar.

## 2. As perguntas

Cada pergunta vem com uma resposta sugerida, e "sim" aceita a sugestão.

> ❓ **Q1 - Para quem é:** Quem vai usar, e onde?
>
> ➡ Amigos, no celular, no fim da viagem.
>
> ❓ **Q2 - Como divide:** Todos pagam a mesma parte?
>
> ➡ Sim, partes iguais. Partes diferentes ficam para depois.
>
> ❓ **Q3 - Exemplo do resultado certo:** Ana pagou 300, Beto pagou 120 e Caio não pagou nada. Caio envia 140 para Ana e Beto envia 20 para Ana. Está certo?
>
> ➡ Sim.

A última é o **gabarito**: um caso com o resultado conhecido. Tudo o que é construído depois é conferido com ele.

## 3. Dois rascunhos para escolher

<img src="../img/pt-BR/drafts.png" width="620" alt="O rascunho A mostra uma tabela com o que cada pessoa pagou, a parte dela e o saldo. O rascunho B, destacado, mostra dois cartões: Caio envia para Ana 140, Beto envia para Ana 20">

A pessoa escolheu o B. A escolha e o motivo ficaram anotados, para nenhuma conversa futura desfazer por engano: a tabela mostrava os números, mas não dizia quem faz o quê.

## 4. O plano e as partes

O plano cabe em [uma página](../../examples/conta-da-viagem/plainflow/PLAN.md). Depois vieram as partes, para aprovar antes de construir:

```
1. Quem paga quem (opus medium)
   É o coração do site.
   Prova: o gabarito, no celular
2. Copiar o acerto (opus low)
   É novo, mas simples.
   Prova: o texto copiado
```

As palavras entre parênteses são o [modelo e o esforço sugeridos](rules.md#qual-modelo-usar-em-cada-parte).

## 5. Parte 1, com a prova

<img src="../img/pt-BR/proof-1.png" width="330" alt="Tela do site pronto no celular. Ana pagou 300, Beto 120, Caio 0. Embaixo, os cartões dizem que Caio envia 140 para Ana e Beto envia 20 para Ana">

| Esperado | Apareceu |
| :- | :- |
| Caio envia 140 para Ana | Caio envia 140 para Ana |
| Beto envia 20 para Ana | Beto envia 20 para Ana |

Ele também testou casos estranhos: um nome muito comprido, um nome vazio, um valor com vírgula e 100 dividido por 3, que precisa fechar até o último centavo.

> Salvei: mostra quem paga quem. Você pode pedir para voltar a este ponto quando quiser.

## 6. Parte 2, com a prova

<img src="../img/pt-BR/proof-2.png" width="330" alt="A mesma tela depois de apertar o botão de copiar, que agora diz Copiado">

O texto copiado, pronto para colar no grupo:

```text
Caio envia para Ana: 140
Beto envia para Ana: 20
```

> Salvei: copia o acerto para mandar no grupo.

## 7. Onde parou

O exemplo termina aqui, com o site funcionando e cada passo salvo. As próximas etapas seriam a revisão por uma ajudante nova e a publicação, que espera o sim da pessoa. Elas não foram feitas neste exemplo.

Para usar o site, [baixe o repositório](install.md#à-mão-pelo-zip) e abra `examples/conta-da-viagem/index.html`. Ele abre em português ou inglês, conforme o seu navegador.
