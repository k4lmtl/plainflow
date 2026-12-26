# As regras que ele segue

[← Voltar ao início](../../README.pt-BR.md) · [English](../en/rules.md)

## Quatro regras de qualidade

1. **Gabarito.** Antes de construir, você e a IA combinam um exemplo do resultado certo. Tudo é conferido com ele.
2. **"Pronto" só com prova.** A IA só diz que terminou depois de mostrar o projeto funcionando, com o que esperava e o que apareceu. Quando não consegue tirar imagens da tela, ela passa alguns passos para você testar.
3. **Olhar novo.** Quem construiu não revisa. Uma ajudante que começa do zero tenta quebrar, antes de publicar e logo depois de cada parte arriscada (jogo salvo, dinheiro, login, dados pessoais).
4. **Alarme.** Cada erro corrigido deixa um teste automático que avisa se ele voltar. A IA prova que o teste funciona quebrando de propósito uma vez.

## Quando ele para e pergunta

- Para aprovar o plano e para aprovar as partes.
- Antes de uma parte planejada que combina com outro modelo ou esforço.
- Num Projeto do Claude Code, antes de cada grupo de partes, para você começar uma tarefa nova.
- Antes de publicar.
- Antes de qualquer coisa que não dá para desfazer, como apagar arquivos, gastar dinheiro ou enviar algo a outras pessoas.

Num projeto novo ou numa mudança grande, ele também entrevista você antes do plano, em rodadas de perguntas com respostas sugeridas, mesmo quando o pedido já vem detalhado. Você pode escolher pular.

Entre esses pontos, ele segue sozinho e avisa em uma linha quando cada etapa termina. Criar contas, aceitar termos, pagar e digitar senhas são sempre passos seus: a IA deixa tudo pronto e guia você.

## Qual modelo usar em cada parte

O Claude tem modelos com forças diferentes, e cada um pode pensar mais ou menos (o esforço). O nome de cada parte termina com a dupla que combina com ela. Você vê isso, com o motivo, na lista que aprova:

```
1. O rato anda e pula (opus medium): é a base do jogo
2. Mais dois inimigos (sonnet medium): repete o que já existe
3. Contador de moedas (opus low): é novo, mas simples e fácil de conferir
4. Salvar a partida (opus high): um erro aqui perde dados
```

É uma sugestão. Antes de cada parte, a IA diz qual modelo ela pede e em qual está. Quando são diferentes, ela passa os dois comandos para você digitar (`/model` e `/effort` no Claude Code) e espera. Você também pode seguir sem trocar.

Uma parte só começa depois de a anterior estar conferida e salva, mesmo quando você pede várias de uma vez.

Num Projeto do Claude Code, ele sugere uma tarefa nova para cada grupo de partes seguidas com a mesma dupla, uma tarefa por vez. Assim, você não troca o esforço no meio de uma conversa longa. O esforço das tarefas novas é uma configuração sua, então ele passa os passos e a mensagem pronta.

Um pedido avulso, fora das partes, nunca espera: a IA avisa em uma linha se um modelo mais leve basta ou se o pedido precisa de um mais forte, e continua. Isso vem uma vez por conversa, menos nos pedidos arriscados, que recebem o aviso sempre.

Os nomes não levam número de versão, então sempre valem para a mais nova. A tabela por trás da escolha, com a data da última conferência, está no [REFERENCE.md](../../skills/plainflow-basics/REFERENCE.md#model-and-effort-for-a-part) (em inglês).

## Como ele poupa os seus limites

- Roda só os testes do que mudou, e todos uma vez no fim.
- Faz o que você pediu e lista as outras ideias em vez de construí-las.
- Não constrói versões extras só para comparar.
- Lê um mapa curto do código em vez do projeto inteiro.

## Mapa do código e decisões

Dois programas pequenos vêm com as skills. Eles só precisam do Python 3 e não enviam nada para lugar nenhum. Se o Python faltar, a IA ajuda você a instalar.

- **Mapa do código** (`code_map.py`): escreve `plainflow/MAP.md`, com o que cada arquivo faz, quais arquivos ele usa e quais o usam. Lê GDScript e cenas da Godot, JavaScript, TypeScript, HTML, CSS, Python e C#. O mapa fica abaixo de uns 12 mil caracteres mesmo num projeto de mil arquivos.
- **Decisões** (`learnings.py`): guarda o que foi decidido, o que foi descartado e o que precisa de cuidado, em `.trail/learnings/`. Cada mudança é comparada com elas antes de salvar. Quando você diz "nunca" ou "sempre", isso vira uma regra que a IA não quebra sem perguntar a você. O formato é o do [Trail-Code](https://github.com/trailhq/Trail-Code).
