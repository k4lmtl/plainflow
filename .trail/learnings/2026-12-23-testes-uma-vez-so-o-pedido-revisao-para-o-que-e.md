---
title: "Testes uma vez, só o pedido, revisão para o que é arriscado"
author: "Claude"
date: 2026-12-23
id: l-a0ee5a89
kind: decision
status: active
touches:
  - skills/plainflow-basics/SKILL.md
  - skills/build-one-part/SKILL.md
  - skills/fresh-eyes-review/SKILL.md
  - skills/plainflow/SKILL.md
---

## Decided
O plainflow economiza com qualquer modelo do Claude: durante a construção roda só os testes do que mudou, uma vez, e todos uma vez no fim da parte; faz só o pedido e anota as outras ideias em `Later`; não constrói segunda versão para comparar nem planta defeitos para testar os testes (o alarme continua sendo quebrado uma vez). A revisão com olhar novo roda antes de publicar e depois de trabalho arriscado (jogo salvo, dados que podem se perder, dinheiro, login, dados pessoais, partes que mudam dados umas das outras), não a cada mudança pequena.

## Tried and ruled out
Manter a revisão em toda funcionalidade nova do caminho pequeno: um teste independente mostrou que ela custa perto de 6 vezes mais (pegou o erro em 3 de 3 contra 0 de 3), então ficou para o que é arriscado.

## Watch out
Fontes: post da Anthropic sobre o Opus 5.6 e o vídeo de ViktorKav (21/12/2026), em que o Opus no esforço máximo levou 16 minutos contra 4 por plantar defeitos e escrever uma segunda versão, e consertou um erro sem avisar. Por isso a regra de contar toda correção. Erro difícil de repetir ou mudança arriscada podem ser conferidos quanto precisarem.
