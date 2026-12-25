# Mexer no próprio plainflow

[← Voltar ao início](../../README.pt-BR.md) · [English](../en/develop.md)

## Como o repositório é organizado

| Pasta | O que guarda |
| :- | :- |
| `skills/` | as 17 skills, uma pasta para cada, com um `SKILL.md` |
| `skills/plainflow-basics/` | as regras em comum, o dicionário e os dois programas |
| `.claude-plugin/` | o que permite ao Claude instalar o conjunto como plugin |
| `docs/` | estas páginas, em inglês e português, e as imagens delas |
| `examples/` | o projeto construído para o [exemplo](example.md) |
| `tools/`, `tests/` | as conferências |

## Antes de enviar uma mudança

```bash
python3 tools/check_skills.py
python3 -m unittest discover -s tests
claude plugin validate .
```

No Windows, use `python` no lugar de `python3`.

- O `check_skills.py` confere cada skill contra as regras do formato: nome, descrição, tamanho, links, menções a outras skills e a tabela de modelos. Ele também guarda as instruções que corrigiram um erro visto no uso real.
- Os testes cobrem o mapa do código, as decisões, a sugestão de modelo e estas páginas (links, imagens e a igualdade entre os dois idiomas).

## Combinados

- As skills são escritas em inglês. A IA sempre conversa no idioma da pessoa.
- As páginas existem em inglês e português. Mude as duas juntas.
- As notas dos salvamentos seguem `type: description`, com a descrição no seu idioma.
- Tudo o que as páginas dizem que o plainflow faz precisa estar numa skill. Tudo o que dizem que foi testado precisa ter sido testado.
