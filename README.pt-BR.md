<h1 align="center">plainflow</h1>

<p align="center">
  <strong>De uma ideia a um site, aplicativo ou jogo funcionando, conversando com o Claude.</strong><br>
  Você diz o que quer com as suas palavras. A IA pergunta, constrói, mostra funcionando e salva cada passo.
</p>

<p align="center">
  <a href="README.md">English</a> · <b>Português</b>
</p>

<p align="center">
  <img src="docs/img/pt-BR/cover.gif" width="768" alt="Exemplo em cinco passos: uma pessoa pede um site para dividir as contas da viagem, responde a uma pergunta aceitando a sugestão, escolhe um de dois rascunhos, vê a tela pronta com o resultado esperado e responde 'ainda não' quando a IA pergunta se publica">
</p>

<p align="center">
  <sub>Exemplo feito para esta página. As telas são reais; as respostas da pessoa foram escritas para ele. <a href="docs/pt-BR/example.md">Veja o exemplo inteiro</a>.</sub>
</p>

<p align="center">
  <a href="#o-que-você-pode-pedir">O que você pode pedir</a> ·
  <a href="#como-funciona">Como funciona</a> ·
  <a href="#instalar">Instalar</a> ·
  <a href="#primeiro-uso">Primeiro uso</a> ·
  <a href="#o-que-já-foi-testado">O que já foi testado</a> ·
  <a href="#perguntas-comuns">Perguntas comuns</a>
</p>

O plainflow é um conjunto de 17 skills (instruções que o Claude segue) para quem não programa. Com elas, a IA trabalha em passos pequenos, com palavras simples e no seu idioma, e só interrompe você quando a decisão é sua.

## O que você pode pedir

Você não precisa aprender o nome das skills. Diga o que quer, e o plainflow escolhe quanto trabalho o pedido exige.

| Você quer | O que acontece |
| :- | :- |
| **Algo novo:** um site, um aplicativo, um jogo, uma ferramenta | O caminho inteiro: perguntas, rascunhos, plano, uma parte de cada vez, revisão e publicação |
| **Continuar um projeto** que você já começou | Ele lê o que existe, conta em que pé está e segue dali |
| **Uma mudança pequena,** como uma cor ou um texto | Três passos: muda, mostra e salva |
| **Consertar algo quebrado** | Ele faz o erro acontecer de novo, conserta e deixa um teste que avisa se voltar |
| **Voltar** para como estava antes | Ele lista os salvamentos em palavras simples, e você escolhe um |

[Veja cada etapa e o que ela faz](docs/pt-BR/stages.md).

## Como funciona

1. **Primeiro, ele entende.** Você recebe poucas perguntas por vez, cada uma com uma resposta sugerida. Muitas vezes basta dizer "sim".
2. **Você vê antes de decidir.** Quando a aparência importa, ele faz dois ou três rascunhos rápidos para você comparar.
3. **Ele constrói uma parte pequena por vez.** Você aprova o plano e a lista de partes antes de qualquer construção.
4. **Ele prova que cada parte funciona.** Você recebe uma imagem da tela, com o que era esperado e o que apareceu. Só então ele diz "pronto".
5. **Ele salva no caminho.** Você pode voltar a qualquer salvamento.

**Quem manda é você.** A IA espera o seu sim para aprovar o plano e as partes, antes de publicar e antes de qualquer coisa que não dá para desfazer. Ela também espera quando uma parte combina com outro modelo do Claude, porque só você consegue trocar. Criar contas, pagar, aceitar termos e digitar senhas são sempre passos seus. [As regras que ele segue](docs/pt-BR/rules.md).

## Instalar

> [!NOTE]
> Este repositório ainda é privado. Por enquanto, estes passos só funcionam para contas do GitHub com acesso a ele.

**Antes de começar,** você precisa do [Claude Code](https://claude.com/claude-code), com a sua conta conectada, e do [git](https://git-scm.com/downloads), que ele usa para baixar o plainflow.

Abra o Claude Code no terminal e cole esta linha:

```text
/plugin install plainflow --marketplace k4lmtl/plainflow
```

Para conferir, digite `/plainflow`: as skills aparecem na lista.

<details>
<summary><strong>No claude.ai</strong></summary>
<br>

Assim o plainflow fica salvo na sua conta e também chega ao Claude Code quando você usa a mesma conta nele.

1. Abra a página [Plugins](https://claude.ai/customize/plugins).
2. Escolha **Add > Add marketplace** (Adicionar > Adicionar marketplace).
3. Digite `k4lmtl/plainflow`. Enquanto o repositório for privado, o Claude pede para você conectar a sua conta do GitHub.
4. Escolha **plainflow** na lista e adicione.

Estes passos seguem as instruções do próprio Claude, mas ainda não foram testados com o plainflow. Para construir um projeto, use o Claude Code: ele trabalha direto na pasta do seu projeto.

</details>

<details>
<summary><strong>Sem o git, ou no aplicativo para computador</strong></summary>
<br>

1. Nesta página, abra o botão verde **Code**, escolha **Download ZIP** e descompacte.
2. Abra o Claude Code na pasta descompactada e peça: *"Instale as skills da pasta skills como minhas skills pessoais, trocando qualquer versão antiga do plainflow."*

</details>

Já tem um plainflow antigo, ou quer atualizar ou remover? Veja [Instalação em detalhe](docs/pt-BR/install.md).

## Primeiro uso

1. Crie uma pasta nova e vazia para o seu projeto e abra o Claude Code nela.
2. Diga o que quer e acrescente "Use o plainflow":

```text
Quero fazer um site
para a minha padaria.
Use o plainflow.
```

A primeira resposta diz em que pasta ele vai trabalhar, explica o caminho em duas frases e traz as primeiras perguntas. Ficou em dúvida? Aceite a sugestão ou peça uma explicação mais simples.

Mais pedidos para copiar:

```text
Já comecei um jogo nesta pasta
e quero continuar. Use o plainflow.
```

```text
Deixe o botão do menu maior.
```

```text
Não entendi. Explique mais simples.
```

```text
Mostre os salvamentos anteriores.
Quero voltar para um deles.
```

> [!TIP]
> Quando a conversa fica longa, a IA oferece um resumo e uma linha para colar numa conversa nova. Aceite: uma conversa nova com um bom resumo funciona melhor do que uma longa demais.

## O que já foi testado

O plainflow é novo. Esta tabela mostra o que já foi usado de verdade até agora.

| Parte | Já usado | Ainda não |
| :- | :- | :- |
| Começar de uma ideia | o exemplo desta página, da primeira pergunta até duas partes prontas, com as respostas da pessoa escritas para ele | um projeto novo de alguém que não programa, do começo ao fim |
| Continuar um projeto | um jogo real, já começado, no Claude Code: construir, provar e salvar funcionaram | outros tipos de projeto |
| Esperar antes de uma parte que combina com outro modelo | funcionou nesse jogo, depois de um lembrete | sem lembrete, num projeto real |
| Revisão por uma ajudante nova | no próprio plainflow | num site ou aplicativo |
| Publicar e o que vem depois | nada ainda | um projeto real passando por essas etapas |
| Instalar | no Claude Code, no Linux | a instalação em uma linha no Windows e no macOS; o claude.ai |

**O que ele não faz:** ele não substitui um especialista onde um erro é grave, como pagamentos, saúde ou dados de outras pessoas. Nesses casos ele acrescenta uma segunda revisão, só de segurança, e mesmo assim vale pedir que alguém qualificado olhe.

## Perguntas comuns

<details>
<summary><strong>Preciso saber programar?</strong></summary>
<br>

Não. A IA faz a parte técnica e resume em palavras simples. A sua parte é responder às perguntas, escolher, aprovar e dar os passos que só você pode dar, como criar uma conta.

</details>

<details>
<summary><strong>Quanto custa?</strong></summary>
<br>

O plainflow é grátis. Ele roda no Claude, então usa a sua conta do Claude e os limites dela. Para gastar menos, ele sugere um modelo mais leve nas partes simples e não repete testes que já passaram.

</details>

<details>
<summary><strong>Alguma coisa vai para a internet sem eu saber?</strong></summary>
<br>

Não. Ele sugere guardar uma cópia privada do seu projeto no GitHub, como reserva, e você pode dizer não. Publicar para outras pessoas sempre espera o seu sim, depois que ele conta quem vai ver, quanto custa e como tirar do ar.

</details>

<details>
<summary><strong>Em que idioma ele fala?</strong></summary>
<br>

No seu. As skills estão escritas em inglês, mas a IA responde no idioma em que você escreve. O dicionário de palavras simples já vem em português e inglês; nos outros idiomas, a IA traduz.

</details>

<details>
<summary><strong>Onde ficam os arquivos do meu projeto?</strong></summary>
<br>

Na pasta do seu projeto. O plainflow cria nela uma pasta chamada `plainflow/`, com o plano, as partes e em que pé está o trabalho, para qualquer conversa nova continuar. [Veja o que ele cria](docs/pt-BR/stages.md#o-que-ele-cria-no-seu-projeto).

</details>

<details>
<summary><strong>Funciona em outras ferramentas de IA?</strong></summary>
<br>

As skills usam o formato aberto [Agent Skills](https://agentskills.io), que outras ferramentas também leem. O plainflow foi feito para o Claude Code e só foi usado no Claude.

</details>

## Para ir além

- [O exemplo inteiro, passo a passo](docs/pt-BR/example.md)
- [Cada etapa, e o que ela cria no seu projeto](docs/pt-BR/stages.md)
- [As regras que ele segue, e qual modelo usar em cada parte](docs/pt-BR/rules.md)
- [Instalação em detalhe](docs/pt-BR/install.md)
- [Mexer no próprio plainflow](docs/pt-BR/develop.md)

## Créditos e licença

O plainflow parte de ideias de Matt Pocock, Addy Osmani, Lauren Tan e outros. O [CREDITS.md](CREDITS.md) (em inglês) diz o que veio de cada um. A [licença é a MIT](LICENSE): você pode usar, mudar e compartilhar, desde que as cópias mantenham o aviso.
