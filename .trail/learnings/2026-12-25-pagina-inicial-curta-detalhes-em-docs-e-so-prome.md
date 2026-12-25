---
title: "Página inicial curta, detalhes em docs/, e só promete o que foi testado"
author: "Claude"
date: 2026-12-25
id: l-62e78b92
kind: decision
status: active
touches:
  - README.md
  - README.pt-BR.md
  - docs/
  - .claude-plugin/
  - examples/
---

## Decided
A página inicial mostra o que pedir, a instalação em uma linha, pedidos para copiar e o que já foi testado. Os detalhes ficam em docs/, em inglês e português, sempre iguais. O exemplo da capa foi construído seguindo as skills, com as respostas da pessoa escritas para ele, e a página diz isso.

## Watch out
Quando o repositório ficar público, tirar o aviso de privado dos dois README e as menções a "privado" em docs/*/install.md. Quando algo da coluna "Ainda não" for usado de verdade, atualizar a tabela nos dois idiomas.
