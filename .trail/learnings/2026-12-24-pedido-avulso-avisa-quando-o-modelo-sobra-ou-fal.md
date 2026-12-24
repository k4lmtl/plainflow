---
title: "Pedido avulso avisa quando o modelo sobra ou falta, sem parar"
author: "Claude"
date: 2026-12-24
id: l-6ae5d290
kind: decision
status: active
replaces: l-d660bad8
touches:
  - skills/build-one-part/SKILL.md
  - skills/plainflow-basics/REFERENCE.md
---

## Decided
- Num pedido avulso (fora das partes do plano), a IA compara o que a tabela pede com o que está ligado e avisa em uma linha, antes de mexer no código, quando algo mais leve basta ou quando o pedido precisa de algo mais forte. Ela continua sem esperar. A pessoa pediu o aviso para baixar em 23/12/2026 e o aviso para subir em 24/12/2026.
- Cada tipo de aviso vem uma vez por conversa. Um pedido arriscado recebe o aviso para subir sempre. As partes do plano continuam com a parada antes da troca.

## Tried and ruled out
- Parar também no pedido avulso: a espera custaria mais do que a economia numa mudança pequena. No pedido arriscado, o aviso diz como interromper e trocar antes.
- Repetir o aviso a cada pedido comum: cansa e não ajuda quem já decidiu não trocar.

## Watch out
- Depois de um aviso, a pessoa pode ter trocado o modelo. A próxima parte do plano precisa conferir de novo, mesmo com a mesma recomendação da parte anterior.
- Numa conversa longa, trocar de modelo faz o novo reler tudo; para baixar, ali só vale sugerir um esforço menor.
