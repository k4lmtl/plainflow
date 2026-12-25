# Instalação em detalhe

[← Voltar ao início](../../README.pt-BR.md) · [English](../en/install.md)

O jeito curto está na [página inicial](../../README.pt-BR.md#instalar). Esta página traz os outros jeitos, como atualizar e remover, e o que fazer quando algo dá errado.

> [!IMPORTANT]
> Use um jeito só. Se você já copiou as skills à mão e agora instala o plugin, fica com duas de cada. Apague antes as cópias antigas: as pastas com as skills do plainflow dentro de `.claude/skills`, na sua pasta de usuário. Você pode pedir ao Claude Code: *"Apague as skills do plainflow da minha pasta de skills pessoais, e mais nada."*

## No Claude Code, em dois comandos

A instalação em uma linha precisa do Claude Code 2.1.275 ou mais novo. Num mais antigo, use estes, um de cada vez:

```text
/plugin marketplace add k4lmtl/plainflow
```

```text
/plugin install plainflow@plainflow
```

Se ele perguntar onde instalar, escolha a opção para você, em todos os projetos.

## Pelo terminal

O mesmo, sem abrir uma conversa:

```bash
claude plugin install plainflow --marketplace k4lmtl/plainflow
```

## À mão, pelo ZIP

Este jeito não precisa do git e também funciona no aplicativo do Claude para computador, na aba **Code**.

1. Na página do repositório, escolha **Code > Download ZIP** e descompacte.
2. Abra o Claude Code na pasta descompactada e peça: *"Instale as skills da pasta skills como minhas skills pessoais, trocando qualquer versão antiga do plainflow."*

Ou copie você mesmo. Abra um terminal na pasta descompactada (no macOS, clique com o botão direito na pasta no Finder e escolha **Novo Terminal na Pasta**; no Windows, abra a pasta no Explorador de Arquivos, digite `powershell` na barra de endereço e aperte Enter) e rode:

macOS ou Linux:

```bash
mkdir -p ~/.claude/skills && cp -R skills/* ~/.claude/skills/
```

Windows (PowerShell):

```powershell
New-Item -ItemType Directory -Force $HOME\.claude\skills
Copy-Item -Recurse -Force skills\* $HOME\.claude\skills\
```

Copie o conjunto inteiro: as etapas dependem umas das outras e da `plainflow-basics`.

## No claude.ai

Na página [Plugins](https://claude.ai/customize/plugins), use **Add > Add marketplace** e digite `k4lmtl/plainflow`, ou **Add > Upload plugin** com o ZIP da página do repositório, sem descompactar. O jeito do marketplace já foi testado uma vez, na web. O envio do ZIP ainda não foi testado.

## Conferir se funcionou

Abra uma conversa nova no Claude Code e digite `/plainflow`. A lista mostra as 17 skills. Depois, numa pasta nova e vazia, peça alguma coisa e acrescente "Use o plainflow". A primeira resposta diz o nome da pasta e traz perguntas numeradas, cada uma com uma resposta sugerida.

## Atualizar

- **Plugin no Claude Code,** pelo terminal, e depois abra uma conversa nova:

```bash
claude plugin marketplace update plainflow
claude plugin update plainflow@plainflow
```

- **claude.ai:** atualize o marketplace que você adicionou, `k4lmtl/plainflow`, com **Check for updates**. Essa opção é do marketplace, e não do plugin. Depois, abra uma conversa nova. Para não precisar fazer isso das próximas vezes, você pode ligar **Sync automatically** no marketplace.
- **À mão:** repita a cópia. Uma skill que uma versão nova renomeou ou tirou continua lá até você apagar a pasta dela.

## Remover

- **Plugin no Claude Code:** `claude plugin uninstall plainflow@plainflow`, no terminal.
- **claude.ai:** abra o plugin na página Plugins e escolha **Remove**.
- **À mão:** apague as pastas do plainflow de `.claude/skills`, na sua pasta de usuário.

Os seus projetos não são tocados.

## Quando algo dá errado

| O que você vê | O que fazer |
| :- | :- |
| O Claude Code não consegue baixar o repositório | Confira se o git está instalado e se o nome é `k4lmtl/plainflow`. Se ainda falhar, use o ZIP. |
| `/plainflow` não mostra nada | Abra uma conversa nova ou digite `/reload-plugins`. |
| O claude.ai continua com a versão antiga depois de remover e adicionar o plugin | O claude.ai guarda uma cópia própria do marketplace. Atualize o marketplace, como explica [Atualizar](#atualizar). |
| Cada skill aparece duas vezes | Você tem o plugin e as cópias feitas à mão. Apague um dos dois, como explica o começo desta página. |
| A IA não segue as etapas | Diga no pedido: "Use o plainflow". |
| Ele retoma o projeto do próprio plainflow | Você abriu o Claude Code numa cópia deste repositório. Comece o seu projeto numa pasta nova e vazia. |
