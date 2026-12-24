# plainflow

*[Read in English](README.md)*

O plainflow é um conjunto de skills de IA que leva uma pessoa sem conhecimento técnico de uma ideia até um projeto digital funcionando e publicado: um site, um aplicativo, um jogo, uma ferramenta. Ele também pega um projeto que alguém já começou e continua de onde parou.

Você conversa com a IA no seu idioma e em palavras simples. A IA faz a parte técnica, confere com capturas de tela antes de dizer que algo está "pronto", salva o progresso para que qualquer passo possa ser desfeito e só para para perguntar nos momentos importantes.

## Como funciona

A skill guia **plainflow** conduz tudo. Ela olha o que você pediu, escolhe quantas etapas são necessárias (trocar uma cor leva três; um aplicativo novo leva todas) e segue a ordem:

| Etapa | Skill | O que acontece |
|---|---|---|
| Início | `plainflow` | A guia: confere os recursos da IA, mede o tamanho do trabalho e conduz as etapas |
| Projeto já começado | `know-the-project` | Lê o que existe e continua da etapa certa |
| 1 | `understand-the-idea` | Perguntas em rodadas, cada uma com uma resposta sugerida; um dicionário do projeto; um exemplo do resultado certo |
| 2 | `see-before-deciding` | Dois ou três rascunhos rápidos para escolher olhando (opcional) |
| 3 | `write-the-plan` | Um plano curto, aprovado por você |
| 4 | `split-into-parts` | Partes pequenas que funcionam sozinhas, aprovadas por você, cada uma com o modelo e o esforço recomendados no nome |
| 5 | `prepare-the-base` | Pasta, ferramentas, primeiro salvamento, cópia online privada |
| 6 | `build-one-part` | Uma parte de cada vez |
| 7 | `check-it-works` | Prova com captura de tela: o que era esperado e o que apareceu |
| 8 | `save-progress` | Salvamentos pequenos, e como voltar a qualquer um deles |
| 9 | `fresh-eyes-review` | Uma ajudante que não construiu tenta quebrar |
| 10 | `publish-online` | No ar, só depois do seu sim |
| 11 | `write-the-docs` | A apresentação do projeto e as decisões importantes |
| 12 | `look-after-it` | Corrigir erros de vez e aprender com cada sessão |
| Apoio | `pass-the-baton` | Um resumo para continuar numa conversa nova |
| Apoio | `explain-again` | A mesma coisa, mais simples |
| Base | `plainflow-basics` | As regras que todas as etapas seguem e o dicionário de palavras simples |

### Quatro regras de qualidade

1. **Gabarito.** Antes de construir, você e a IA combinam um exemplo do resultado certo. Tudo é conferido com ele.
2. **"Pronto" só com prova.** A IA só diz que terminou depois de mostrar uma captura de tela do app funcionando, com o que esperava e o que apareceu.
3. **Olhar novo.** Quem construiu não revisa. Uma ajudante que começa do zero tenta quebrar, antes de publicar e logo depois de cada parte arriscada (jogo salvo, dinheiro, login, dados pessoais), não a cada mudança pequena.
4. **Alarme.** Cada erro corrigido deixa um teste automático que avisa se o erro voltar, provado quebrando de propósito.

Para cada tarefa sair barata com qualquer modelo do Claude, a IA roda só os testes do que mudou, e todos uma vez no fim; faz o que você pediu e lista as outras ideias em vez de construí-las; e não constrói versões extras só para comparar.

### Mapa do código e decisões

Dois programas pequenos vêm com as skills, em `skills/plainflow-basics/scripts/`. Eles só precisam do Python 3 e não enviam nada para lugar nenhum.

- `code_map.py` escreve `plainflow/MAP.md`: para cada arquivo, o que ele define, quais arquivos usa e quais o usam. A IA lê esse mapa no começo de cada conversa em vez de ler o projeto inteiro de novo. Ele lê GDScript e cenas da Godot, JavaScript, TypeScript, HTML, CSS, Python e C#. O mapa fica abaixo de uns 12 mil caracteres (cerca de 3 mil tokens) mesmo em projetos de mil arquivos; o resto está a um comando de distância (`--focus`).
- `learnings.py` guarda as decisões em `.trail/learnings/` (o que foi decidido, o que foi descartado, o que precisa de cuidado), no mesmo formato do [Trail-Code](https://github.com/trailhq/Trail-Code), e confere cada mudança contra elas antes de salvar. Uma decisão marcada como "regra que nunca se quebra" nunca é quebrada sem perguntar a você. Esses arquivos são a única cópia: se você usa um Projeto do Claude Code ou outra memória que dura entre conversas, ela recebe só uma linha apontando para eles.

### Qual modelo usar em cada parte

O nome de cada parte termina com o modelo e o esforço que combinam com ela. Você os vê, com o motivo de cada um, na lista que aprova:

```
1. O rato anda e pula (opus medium): é a base do jogo
2. Mais dois inimigos (sonnet medium): repete o que já existe
3. Contador de moedas (opus low): é novo, mas simples e fácil de conferir
4. Salvar a partida (opus high): um erro aqui perde dados
```

É uma sugestão. Antes de cada parte, a IA diz qual modelo ela pede e em qual está. Quando são diferentes, ela passa os dois comandos para você digitar (`/model` e `/effort` no Claude Code) e espera; você também pode seguir sem trocar. Num pedido avulso, fora das partes, ela não espera: se um modelo ou esforço mais leve basta, ou se o pedido precisa de um mais forte, avisa em uma linha e continua. Isso vem uma vez por conversa, menos nos pedidos arriscados, que recebem o aviso sempre. Tickets que você escreveu antes do plainflow ficam como estão: um modelo escrito dentro deles também vale. Os nomes não levam número de versão, então sempre apontam para a mais nova. A tabela por trás da escolha, com a data da última conferência, fica em `skills/plainflow-basics/REFERENCE.md`.

### Quando a IA para e pergunta

Para aprovar o plano, para aprovar as partes, quando uma parte combina com outro modelo ou esforço, antes de publicar e antes de qualquer coisa que não dá para desfazer. Criar contas, aceitar termos, pagar e digitar senhas são sempre passos seus; a IA deixa tudo pronto e guia você.

## Instalar

O plainflow segue o formato aberto [Agent Skills](https://agentskills.io) (arquivos `SKILL.md`) e foi feito primeiro para o [Claude Code](https://claude.com/claude-code). Instale o conjunto inteiro: as etapas dependem umas das outras e da `plainflow-basics`.

Antes de começar, instale o Claude Code e entre na sua conta nele, seguindo os passos da página dele. Para abrir o Claude Code numa pasta, abra um terminal nela (veja "À mão" abaixo) e digite `claude`.

1. Pegue os arquivos: na página do projeto no GitHub, escolha **Code → Download ZIP** e descompacte (ou baixe uma cópia com `git clone`).
2. O jeito mais fácil: abra o Claude Code na pasta descompactada e peça *"Instale as skills da pasta skills como minhas skills pessoais, trocando qualquer versão antiga do plainflow."*
3. Comece o seu projeto numa pasta nova e vazia, não na pasta baixada. Uma cópia feita com `git clone` guarda os arquivos de trabalho do próprio plainflow (`plainflow/`), então pedir o plainflow ali continuaria o projeto do próprio plainflow.

À mão: abra um terminal na pasta descompactada (no macOS, clique com o botão direito na pasta no Finder e escolha **Novo Terminal na Pasta**; no Windows, abra a pasta no Explorador de Arquivos, digite `powershell` na barra de endereço e aperte Enter). Depois copie todas as pastas de dentro de `skills/` para a sua pasta de skills pessoais:

- macOS ou Linux: `mkdir -p ~/.claude/skills && cp -R skills/* ~/.claude/skills/`
- Windows (PowerShell): `New-Item -ItemType Directory -Force $HOME\.claude\skills; Copy-Item -Recurse -Force skills\* $HOME\.claude\skills\`

Ao atualizar, a cópia troca as skills de mesmo nome; uma skill que a versão nova renomeou ou tirou continua lá até você apagar a pasta dela.

Depois abra o Claude Code na pasta do seu projeto e diga o que quer fazer, por exemplo: *"Quero fazer um site para a minha padaria. Use o plainflow."*

## Para quem quer contribuir

- As skills são escritas em inglês; a IA sempre conversa com a pessoa no idioma dela.
- `python3 tools/check_skills.py` (ou `python` no Windows) confere todas as skills com as regras do formato (nome, descrição, tamanho, links, menções a outras skills e programas, e a tabela de modelo e esforço).
- `python3 -m unittest discover -s tests` roda os testes do mapa do código e das decisões, em projetos pequenos em `tests/fixtures/` cujas ligações já são conhecidas, e da conferência de modelo e esforço.
- As notas dos salvamentos seguem `tipo: descrição`, com a descrição no idioma de quem contribui.
- A pasta `plainflow/` é o projeto do próprio plainflow, guardado com ele: situação, plano e diários de teste.

## Créditos e licença

Licença MIT, veja [LICENSE](LICENSE). O plainflow se apoia no trabalho de Matt Pocock, Addy Osmani, Lauren Tan e outras pessoas; veja [CREDITS.md](CREDITS.md).
