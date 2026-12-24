---
title: "Modelo escrito dentro de ticket antigo também vale"
author: "Claude"
date: 2026-12-24
id: l-6fc992b8
kind: decision
status: active
touches:
  - skills/build-one-part/SKILL.md
  - skills/know-the-project/SKILL.md
---

## Decided
- Num ticket escrito antes do plainflow, o modelo e o esforço que já estão dentro do arquivo valem como a recomendação, na versão atual do modelo. O ticket não é renomeado nem reescrito. Nas partes que o plainflow cria, o nome continua sendo o único lugar.
- A comparação do modelo é a primeira coisa numa parte planejada, com uma linha obrigatória antes de ler ou mudar código: o que o ticket pede e em qual modelo a IA está. A pessoa pediu as duas correções em 24/12/2026, depois que a IA fez um ticket em outro modelo sem avisar.

## Tried and ruled out
- Tratar o ticket antigo como sem recomendação: em duas simulações, a IA renomeou e reescreveu o ticket da pessoa.

## Watch out
- As simulações não repetiram a falha original: a versão anterior também parou nelas. A causa pode ser a etapa não ter sido lida naquela conversa.
