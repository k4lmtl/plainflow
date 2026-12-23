---
title: "Modelo e esforço só no nome de cada parte"
author: "Claude"
date: 2026-12-23
id: l-2e106961
kind: decision
status: active
replaces: l-0f082e20
touches:
  - skills/split-into-parts/SKILL.md
  - skills/plainflow-basics/REFERENCE.md
---

## Decided
- O modelo e o esforço recomendados ficam só no nome de cada parte: no título e no nome do arquivo (`03-pulo-duplo-opus-medium.md`). A lista que aparecia depois da divisão saiu; o motivo de cada escolha vai na lista que a pessoa aprova. A pessoa pediu isso em 23/12/2026, para a IA não repetir trabalho.
- O nome usa `sonnet` ou `opus` sem número de versão: no Claude Code esses nomes apontam para a versão mais nova, então o nome não envelhece.
- A tabela de escolha fica só em `plainflow-basics/REFERENCE.md`, com a data da última conferência e os números usados.
- A troca é sempre da pessoa. Antes de uma parte que pede outro modelo ou esforço, a IA passa os comandos e espera.

## Tried and ruled out
- Lista completa depois de montar as partes: repetia a lista da aprovação e se perdia ao abrir outra conversa.
- Sonnet acima do esforço médio: em 22/12/2026 custava quase o mesmo que o Opus no baixo e ia pior.
- Colchetes no nome, como `[opus medium]`: colchetes já marcam o que falta preencher.
- Fixar o modelo dentro das skills: a troca aconteceria sem a pessoa saber, e o nome envelheceria.

## Watch out
- Mudar a recomendação de uma parte mexe em três lugares juntos: título, nome do arquivo e `Current part` no `STATUS.md`.
- Trocar de modelo no meio de uma conversa longa faz o modelo novo reler tudo; trocar só o esforço, não.
