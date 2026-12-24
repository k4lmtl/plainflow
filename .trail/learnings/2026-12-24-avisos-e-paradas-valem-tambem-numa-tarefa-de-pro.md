---
title: "Avisos e paradas valem também numa tarefa de Projeto"
author: "Claude"
date: 2026-12-24
id: l-4ced41f4
kind: decision
status: active
replaces: l-6fc992b8
touches:
  - skills/plainflow-basics/SKILL.md
  - skills/build-one-part/SKILL.md
  - skills/check-it-works/SKILL.md
---

## Decided
- Num ticket escrito antes do plainflow, o modelo e o esforço que já estão dentro do arquivo valem como a recomendação, na versão atual do modelo. O ticket não é renomeado nem reescrito. Nas partes que o plainflow cria, o nome continua sendo o único lugar.
- A comparação do modelo é a primeira coisa numa parte planejada, com uma linha obrigatória antes de ler ou mudar código. A pessoa pediu as duas correções em 24/12/2026.
- O que uma skill manda dizer à pessoa vai numa mensagem; lista de progresso não conta. Parar numa decisão que só a pessoa pode tomar é terminar certo, também numa tarefa de Projeto do Claude Code.

## Tried and ruled out
- Só reforçar a regra na etapa de construção: a IA tinha lido a regra e seguiu mesmo assim, porque ali é orientada a não parar.
- Tratar o ticket antigo como sem recomendação: a IA renomeava e reescrevia o ticket da pessoa.

## Watch out
- A falha só aparece em simulação quando o ajudante recebe a orientação de uma tarefa de Projeto (seguir sem perguntar, progresso na lista). Com ela, a versão anterior falhou em 3 de 3 e a nova acertou em 3 de 3. Sem ela, as duas passam e o teste engana.
- Numa tarefa de Projeto, a troca é no seletor de modelo embaixo da caixa de mensagem.
