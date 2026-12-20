---
layout: post
title: "Como criar um servidor estático de HTML com Node.js (ou sem instalar nada no projeto)"
description: "Precisa abrir um HTML por http://localhost em vez de file://? Um comando resolve: npx serve ou python -m http.server. E, se quiser o servidor dentro do projeto, o server.js com connect e serve-static revisado."
category: Desenvolvimento
keywords: servidor estático, servidor local, HTML, Node.js, npx serve, python http.server, connect, serve-static, localhost, server.js, file://, CORS
note: "Versão revisada e atualizada de um texto que publiquei no [Medium](https://medium.com/@flavioricardo/como-criar-um-servidor-est%C3%A1tico-de-html-com-node-js-4e7a7ee0a1fd) em 04/07/2019."
---

Pra ver uma página estática rodando em `http://localhost` você não precisa mais criar projeto, instalar dependência nem escrever código: `npx serve` ou `python -m http.server` resolvem em uma linha. Esse texto mostra os dois, o cuidado que quase ninguém comenta (eles abrem a pasta pra sua rede) e a versão em **Node.js** que escrevi em 2019, revisada.
{: .lede}

Na arte da criação de _HTML_ semânticos e _CSS_ ultra organizados, que pela união de seus poderes fazem nascer páginas fantásticas, me deparei com a necessidade de criar um servidor _HTTP_ pra servir páginas estáticas.

Nem sempre estou trabalhando com algum _framework_ ou _lib_ como **React**, que já traz o seu. Acontece de às vezes estar literalmente construindo o estático que será usado em **WordPress** ou em outra tecnologia um pouco mais convencional. E aí veio a necessidade: subir um servidor estático da maneira mais simples e rápida, sem alterar o código em si.

## Por que não abrir o arquivo direto

Dar dois cliques no `index.html` funciona, até a página crescer um pouco. O endereço vira `file:///C:/...`, e nele o navegador bloqueia algumas coisas por segurança: `<script type="module">` e `fetch` de um arquivo vizinho, por exemplo, falham com erro de **CORS** no console. Caminho que começa com barra (`/css/estilo.css`) também quebra, porque a barra passa a ser a raiz do disco e não a do site.

Com um servidor local, a página se comporta como vai se comportar no ar.

## O jeito de hoje: uma linha

Entre na pasta do projeto pelo terminal e escolha um dos dois.

**Se você tem Node.js:**

```bash
npx serve
```

Na primeira vez o `npx` pergunta se pode baixar o pacote (responda `y`). Depois é só abrir `http://localhost:3000` (se a porta 3000 estiver ocupada ele escolhe outra, então confira o endereço que aparece no terminal). Nada é gravado no seu projeto, nem `package.json`, nem `node_modules`.

Se o **PowerShell** reclamar que "a execução de scripts foi desabilitada neste sistema", use `npx.cmd serve`. É o mesmo programa, só que sem passar pelo script que o Windows bloqueia (vale também pro `npm`, que vira `npm.cmd`).

**Se você tem Python:**

```bash
python -m http.server
```

Esse já vem dentro do Python, não baixa nada. O endereço é `http://localhost:8000`. No Mac e no Linux o comando costuma ser `python3` no lugar de `python`.

Nos dois casos, `Ctrl + C` no terminal derruba o servidor.

Tem duas diferenças que podem te confundir. O `serve` tira o `.html` do endereço: você abre `/sobre.html` e ele redireciona pra `/sobre`, o que pode não ser igual ao servidor onde o site vai morar. Já o do Python não informa a codificação da página, então sem um `<meta charset="utf-8">` no HTML os acentos podem aparecer trocados (e essa linha deveria estar lá de qualquer jeito).

## O cuidado: a pasta fica aberta pra rede

Por padrão, os dois aceitam conexão de qualquer aparelho que alcance o seu computador, não só do seu navegador. Isso é ótimo pra testar a página no celular, e nem tanto no Wi-Fi do café. E eles servem tudo o que está na pasta: testei com um arquivo `.env` (aquele onde costumam morar as senhas do projeto) e os dois entregaram sem reclamar.

Pra deixar só no seu computador, informe o endereço `127.0.0.1`:

```bash
npx serve -l tcp://127.0.0.1:3000
```

```bash
python -m http.server 8000 --bind 127.0.0.1
```

E se o projeto tem uma pasta só com o que é público, sirva ela em vez da raiz:

```bash
npx serve -l tcp://127.0.0.1:3000 public
```

```bash
python -m http.server 8000 --bind 127.0.0.1 --directory public
```

## A versão "na mão", com Node.js

A solução que encontrei em 2019 foi usar **Node.js** e, junto dele, as dependências **connect** e **serve-static**. Ela ainda funciona, e ainda faz sentido quando você quer o servidor dentro do projeto, com a mesma versão pra todo mundo do time, ou quando precisa mexer no comportamento dele.

Na época usei o **yarn**. Hoje vou de **npm**, que já vem com o Node.js (a versão atual do serve-static pede o Node 18 ou mais novo):

```bash
npm init -y
npm install --save-dev connect serve-static
```

Coloque os arquivos do site numa pasta `public` e crie, fora dela, um arquivo chamado `server.js`:

```js
const path = require("node:path");
const connect = require("connect");
const serveStatic = require("serve-static");

const pasta = path.join(__dirname, "public");

connect()
  .use(serveStatic(pasta))
  .listen(8080, "127.0.0.1", () => {
    console.log("Servidor lindão rodando em http://localhost:8080");
  });
```

Pronto. É só isso. Sério. Rode `node server.js` e abra `http://localhost:8080`.

Além do `const` no lugar do `var`, mudaram duas coisas em relação ao original. A primeira é a pasta: em 2019 eu servia a raiz do projeto inteira, e junto com a página iam o próprio `server.js` e a `node_modules`. A segunda é o `"127.0.0.1"`, que deixa o servidor só no seu computador. De brinde, o serve-static ignora arquivo que começa com ponto, então um `.env` esquecido na pasta devolve 404.

Se o Node reclamar que `require is not defined`, o seu `package.json` está com `"type": "module"`. Renomeie o arquivo pra `server.cjs` e rode `node server.cjs` (e use esse nome também no script logo abaixo).

Como plus, dá pra automatizar no `package.json`. O `npm init` já criou um bloco `scripts` lá, então é só colocar a linha `server` dentro dele:

```json
"scripts": {
  "server": "node server.js"
}
```

Agora é só rodar `npm run server`. O resultado é o mesmo do comando anterior.

## Qual usar

Pra dar uma olhada rápida numa página, `npx serve` ou `python -m http.server`, o que você já tiver instalado. Pra um projeto que fica, o `server.js`. Nenhum deles recarrega a página sozinho quando você salva o arquivo (isso é trabalho pra uma ferramenta como o **Vite**), e nenhum é pra colocar o site no ar: a própria documentação do Python avisa que o dele não é recomendado pra produção.

Em 2019 eu queria a maneira mais simples e rápida, e ela levava um arquivo, duas dependências e um script. Hoje leva uma linha. Entre na pasta, rode o comando e volte pro que interessa, que é o _HTML_!
