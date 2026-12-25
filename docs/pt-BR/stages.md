# Cada etapa, e o que ela cria

[← Voltar ao início](../../README.pt-BR.md) · [English](../en/stages.md)

Você não chama as etapas pelo nome. A guia, `plainflow`, escolhe as que o seu pedido precisa e segue a ordem.

## Quanto trabalho cada pedido leva

| Caminho | Quando | O que roda |
| :- | :- | :- |
| mínimo (`tiny`) | uma mudança pequena num projeto que funciona | construir, conferir, salvar |
| rápido (`quick`) | algo visual, ou um teste para olhar | rascunhos, construir, conferir, salvar |
| pequeno (`small`) | uma novidade num projeto que funciona | uma rodada curta de perguntas, construir, conferir, salvar; revisão quando há risco |
| completo (`full`) | um projeto novo, ou uma novidade grande ou ainda vaga | todas as etapas abaixo |
| cuidadoso (`careful`) | dinheiro, dados pessoais, login, outras pessoas ou algo que não dá para desfazer | todas as etapas, com uma segunda revisora que só olha a segurança |

Na dúvida, ele começa pelo caminho menor e sobe quando aparece um risco.

## As etapas

| Etapa | Skill | O que acontece |
| :- | :- | :- |
| Início | `plainflow` | Confere os recursos da IA, mede o tamanho do trabalho e conduz as etapas |
| Projeto já começado | `know-the-project` | Lê o que existe e continua da etapa certa |
| 1 | `understand-the-idea` | Perguntas em rodadas, cada uma com uma resposta sugerida; um dicionário das palavras do projeto; um exemplo do resultado certo |
| 2 | `see-before-deciding` | Dois ou três rascunhos rápidos para escolher olhando (opcional) |
| 3 | `write-the-plan` | Um plano curto, aprovado por você |
| 4 | `split-into-parts` | Partes pequenas que funcionam sozinhas, aprovadas por você |
| 5 | `prepare-the-base` | A pasta, as ferramentas, o primeiro salvamento e, se você quiser, uma cópia online privada |
| 6 | `build-one-part` | Uma parte de cada vez |
| 7 | `check-it-works` | Prova com uma imagem da tela: o que era esperado e o que apareceu |
| 8 | `save-progress` | Salvamentos pequenos, e como voltar a qualquer um deles |
| 9 | `fresh-eyes-review` | Uma ajudante que não construiu tenta quebrar |
| 10 | `publish-online` | No ar, só depois do seu sim |
| 11 | `write-the-docs` | A apresentação do projeto e as decisões importantes |
| 12 | `look-after-it` | Corrige erros de vez e aprende com cada sessão |
| A qualquer hora | `pass-the-baton` | Um resumo para continuar numa conversa nova |
| A qualquer hora | `explain-again` | A mesma coisa, mais simples |
| Sempre | `plainflow-basics` | As [regras](rules.md) que todas as etapas seguem e o dicionário de palavras simples |

## O que ele cria no seu projeto

Tudo fica na pasta do seu projeto.

| Arquivo | O que guarda |
| :- | :- |
| `plainflow/STATUS.md` | em que pé está o trabalho e o que vem depois |
| `plainflow/PLAN.md` | o plano, com o exemplo do resultado certo |
| `plainflow/GLOSSARY.md` | as palavras do seu projeto |
| `plainflow/parts/` | um arquivo por parte, com a prova dela |
| `plainflow/MAP.md` | um mapa do código, para a IA não reler tudo |
| `.trail/learnings/` | as decisões, e o motivo de cada uma |

Você não precisa abrir esses arquivos, mas pode: eles são escritos no seu idioma. Veja os [do exemplo](../../examples/conta-da-viagem/plainflow).
