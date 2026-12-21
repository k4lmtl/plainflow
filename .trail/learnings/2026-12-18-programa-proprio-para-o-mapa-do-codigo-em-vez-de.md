---
title: "Programa próprio para o mapa do código, em vez de instalar o Trail-Code"
author: "Claude"
date: 2026-12-18
id: l-ac58e029
kind: decision
status: active
touches:
  - skills/plainflow-basics/scripts/code_map.py
  - skills/plainflow-basics/scripts/learnings.py
---

## Decided
- O plainflow tem seus próprios programas (`code_map.py` e `learnings.py`), em Python só com a biblioteca padrão. A pessoa escolheu isso em 18/12/2026: mais simples, nada sai do computador, e o mapa sai no formato que o plainflow precisa.
- Os programas ficam em `skills/plainflow-basics/scripts/`, não em `tools/`, porque só a pasta `skills/` chega ao computador de quem instala o plainflow.
- As decisões usam o formato do Trail-Code (`.trail/learnings/`, Decided / Tried and ruled out / Watch out, `kind: guardrail` para "sempre seguir"), para que o Trail-Code leia os mesmos arquivos se um dia for instalado.

## Tried and ruled out
- Instalar o Trail-Code: pede Node, envia dados de uso anônimos por padrão e lê conversas antigas na primeira vez.
- tree-sitter para ler o código: mais preciso, mas é mais uma instalação que pode falhar no Windows. A primeira versão usa leitura própria (o `ast` do Python para Python, padrões de texto sem comentários e textos para o resto).

## Watch out
- O mapa não vê ligações feitas enquanto o jogo roda (`get_node` por nome, `$No`, `call("nome")`, sinais ligados por texto). Um arquivo sem ligação no mapa pode estar em uso.
- Cada linguagem nova precisa de um projeto de teste em `tests/fixtures/` com as ligações conhecidas.
