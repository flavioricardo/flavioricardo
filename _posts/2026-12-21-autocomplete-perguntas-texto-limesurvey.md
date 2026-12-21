---
layout: post
title: "Autocomplete em perguntas de texto no LimeSurvey (sem biblioteca nenhuma)"
description: "O LimeSurvey ainda não sugere respostas numa pergunta de texto curto. Com um CSV, uma classe CSS e um datalist do próprio HTML, o participante digita e escolhe da lista. E a versão com jQuery UI de 2019, corrigida."
category: Desenvolvimento
keywords: LimeSurvey, autocomplete, datalist, pergunta de texto curto, Short free text, custom.js, CSV, jQuery UI, JavaScript, questionário, enquete
note: "Versão revisada e atualizada de um texto que publiquei no [Medium](https://medium.com/@flavioricardo/autocomplete-em-perguntas-de-texto-no-limesurvey-de186ccc2cdf) em 08/02/2019."
---

O **LimeSurvey** continua sem autocomplete nativo na pergunta de texto curto, mas hoje você não precisa mais de três bibliotecas pra ter um: o elemento `<datalist>` do próprio HTML faz as sugestões, e umas vinte linhas de JavaScript ligam ele a uma lista em CSV. Esse texto mostra esse caminho, o lugar certo pra colocar o código no LimeSurvey atual e a versão com **jQuery UI** que escrevi em 2019, com os erros que ela tinha corrigidos.
{: .lede}

Já conhecia o **LimeSurvey** de outros verões, mas nunca tinha de fato trabalhado com ele, até que num trabalho me pediram pra instalar e personalizar o dito cujo pra rodar enquetes com fins educacionais.

O **LimeSurvey** já traz um monte de modelos de pergunta: tabelas, listas com _checkboxes_, botões do tipo rádio, campos de texto de uma ou várias linhas, _sliders_, entre outros.

Porém, quando a lista de respostas possíveis é enorme (no meu caso, nomes de escolas), uma pergunta do tipo rádio vira uma rolagem sem fim, e transformar ela numa caixa de seleção nem sempre é o que o cliente quer. É aí que entra o autocomplete: a pessoa começa a digitar e o campo sugere os nomes que batem.

## Ainda não é nativo

Antes de reescrever esse texto fui conferir se o **LimeSurvey** tinha resolvido isso nesses quase oito anos. A página da pergunta **Short free text** (texto livre curto) no manual atual, que já fala da versão 7, lista todas as opções dela: prefixo, sufixo, largura, limite de caracteres, validação, mapa, cronômetro... e nada de sugestão de resposta. Então a solução continua sendo na mão.

O que mudou foi o "na mão". Em 2019 eu precisei do **jQuery UI** pro autocomplete e de mais uma biblioteca pra ler o CSV. Hoje o navegador já sabe sugerir valores sozinho.

## Os ingredientes

Três coisas, nessa ordem.

**1. O CSV com as respostas.** Um nome por linha, sem cabeçalho, salvo em **UTF-8** (senão os acentos chegam trocados). Coloque o arquivo numa pasta pública do servidor onde o **LimeSurvey** está, por exemplo `/limesurvey/assets/csv/escolas.csv`, e confira que ele abre no navegador por esse endereço.

**2. Uma classe na pergunta.** Nas configurações da pergunta de texto curto, na parte de exibição (**Display**), preencha o campo **CSS class** com `escolaAutocomplete`. Os nomes de tela aqui são os do painel em inglês. O **LimeSurvey** coloca essa classe no container da pergunta, e é por ela que o código encontra o campo certo.

**3. O lugar do código.** O manual reserva o arquivo `scripts/custom.js` do tema pro seu JavaScript. Os temas que vêm com o **LimeSurvey** não podem ser editados direto, então o caminho é criar um tema seu a partir deles: **Configuration** > **Themes**, os três pontinhos ao lado do **Fruity TwentyThree** > **Theme editor** > **Extend**. No tema novo, abra o `custom.js`, cole o código e salve. Depois é só escolher esse tema nas configurações do questionário.

## O código de hoje

```js
$(document).on('ready pjax:scriptcomplete', function () {
  const campos = document.querySelectorAll('.escolaAutocomplete input.form-control');
  if (campos.length === 0) return;

  fetch('/limesurvey/assets/csv/escolas.csv')
    .then((resposta) => {
      if (!resposta.ok) throw new Error('CSV não encontrado: ' + resposta.status);
      return resposta.text();
    })
    .then((texto) => {
      let lista = document.getElementById('lista-escolas');
      if (!lista) {
        lista = document.createElement('datalist');
        lista.id = 'lista-escolas';
        texto.split(/\r?\n/)
          .map((linha) => linha.trim())
          .filter(Boolean)
          .forEach((nome) => lista.append(new Option(nome, nome)));
        document.body.append(lista);
      }

      campos.forEach((campo) => {
        campo.setAttribute('list', lista.id);
        campo.autocomplete = 'off';
      });
    })
    .catch(console.error);
});
```

Indo por partes:

- O `ready pjax:scriptcomplete` é o mesmo que o manual do **LimeSurvey** usa nos exemplos dele. O `pjax:scriptcomplete` existe porque o tema pode trocar de página sem recarregar o navegador, e aí o "página pronta" comum só dispara uma vez.
- Se a página não tem nenhum campo com a classe, o código para ali e nem baixa o CSV.
- O `fetch` baixa o arquivo, e cada linha não vazia vira uma `<option>` dentro do `<datalist>`.
- O atributo `list` liga o campo à lista. O `autocomplete = 'off'` desliga o histórico do próprio navegador, que senão disputa espaço com as suas sugestões.

Pronto. O participante digita "muni" e o navegador mostra as escolas que têm "muni" no nome.

## O que o datalist não faz

Ele **sugere, não obriga**. A pessoa ainda pode digitar um nome que não está na lista e seguir em frente. Se a resposta precisa sair da lista, sim ou sim, talvez a pergunta certa seja mesmo uma **List (Dropdown)**, e o autocomplete fica pros casos em que "outro" também vale.

A aparência das sugestões e a regra de comparação são do navegador, e mudam um pouco entre **Chrome**, **Firefox** e **Safari**. Você não escolhe, por exemplo, se a busca ignora acento. Se precisa controlar isso, aí volta o **jQuery UI**.

## A versão de 2019, com jQuery UI, corrigida

Na época eu adicionei o **jQuery UI** e o **jQuery CSV** ao tema, carreguei o CSV com um `$.get`, transformei num _Array_ e alimentei o autocomplete com ele. A ideia continua boa, mas o código tinha três problemas que só vi agora:

- O teste `if ($.find('.escolaAutocomplete .form-control'))` era sempre verdadeiro, porque o `$.find` devolve uma lista, e lista vazia também conta como "sim" no JavaScript. Ou seja, o CSV era baixado em toda página do questionário, tivesse a pergunta ou não. O certo é olhar o `.length`.
- O `fullArray` era criado sem `var`, então virava uma variável global (o tipo de coisa que funciona até não funcionar).
- O `$.trim(item)` recebia uma linha inteira do CSV, que é um _Array_, e não o texto. Com uma coluna só passava batido; com duas, o nome vinha grudado com a vírgula e a segunda coluna. Além disso, o `$.trim` foi descontinuado no **jQuery** 3.5 em favor do `.trim()` do próprio JavaScript.

O **LimeSurvey** já carrega o **jQuery**, então você só precisa incluir no tema o **jQuery UI** (o JS e o CSS dele; a linha atual é a 1.14) e o **jQuery CSV**. O código corrigido fica assim:

```js
$(document).on('ready pjax:scriptcomplete', function () {
  const $campo = $('.escolaAutocomplete input.form-control');
  if ($campo.length === 0) return;

  $.get('/limesurvey/assets/csv/escolas.csv', function (dados) {
    const nomes = $.csv.toArrays(dados)
      .map((linha) => (linha[0] || '').trim())
      .filter(Boolean);

    const semAcento = (texto) =>
      texto.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();

    $campo.autocomplete({
      source: (pedido, responder) => {
        const busca = semAcento(pedido.term);
        responder(nomes.filter((nome) => semAcento(nome).includes(busca)));
      },
    });
  });
});
```

O `linha[0]` pega a primeira coluna do CSV. Se o seu arquivo tem o nome em outra coluna, troque o número.

O `source` em forma de função é o que faz a busca ignorar acento: o `semAcento` tira os acentos e põe tudo em minúscula dos dois lados, então "colegio" acha "Colégio". Se você passar só a lista (`source: nomes`), o **jQuery UI** compara sem diferenciar maiúscula, mas o acento conta.

## Qual usar

Lista simples, sem exigência de visual: `<datalist>`, sem biblioteca nenhuma. Precisa de busca sem acento, de sugestões com o estilo do tema ou de mais de um dado por item: **jQuery UI**. Nos dois casos, a fonte pode ser um CSV, um JSON ou o que você tiver; o importante no final é virar uma lista de textos.

Em 2019 eu terminei esse texto dizendo pra não esquecer de importar o **jQuery**, o **jQuery UI** e o **jQuery CSV**. Hoje dá pra não importar nenhum dos três.
