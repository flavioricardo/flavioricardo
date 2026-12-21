---
pt: /blog/2026-12-21-autocomplete-perguntas-texto-limesurvey/
title: "Autocomplete in LimeSurvey text questions (with no library at all)"
description: "LimeSurvey still doesn't suggest answers in a short text question. With a CSV file, a CSS class and HTML's own datalist, participants type and pick from the list. Plus the 2019 jQuery UI version, fixed."
category: Development
keywords: LimeSurvey, autocomplete, datalist, Short free text, custom.js, CSV, jQuery UI, JavaScript, survey, questionnaire
note: "This is a revised and updated version of a post I published on [Medium](https://medium.com/@flavioricardo/autocomplete-em-perguntas-de-texto-no-limesurvey-de186ccc2cdf) (in Portuguese) on Feb 8, 2019."
---

**LimeSurvey** still has no built-in autocomplete for short text questions, but you no longer need three libraries to get one: HTML's own `<datalist>` element shows the suggestions, and about twenty lines of JavaScript connect it to a CSV list. This post covers that approach, the right place for the code in today's LimeSurvey, and the **jQuery UI** version I wrote in 2019, with its bugs fixed.
{: .lede}

I'd heard of **LimeSurvey** for years but had never really worked with it, until a job asked me to install and customize it to run surveys for educational purposes.

**LimeSurvey** ships with plenty of question types: arrays, checkbox lists, radio buttons, single and multi-line text fields, sliders, and more.

But when the list of possible answers is huge (in my case, school names), a radio question turns into endless scrolling, and a dropdown isn't always what the client wants. That's where autocomplete comes in: people start typing and the field suggests the names that match.

## Still not built in

Before rewriting this post I checked whether **LimeSurvey** had solved this in the last eight years or so. The **Short free text** page in the current manual, which already talks about version 7, lists every setting of the question type: prefix, suffix, width, character limit, validation, map, timer... and nothing about suggested answers. So it's still a do-it-yourself job.

What changed is how much "yourself" it takes. In 2019 I needed **jQuery UI** for the autocomplete and one more library to read the CSV. Today the browser can suggest values on its own.

## The ingredients

Three things, in this order.

**1. A CSV with the answers.** One name per line, no header, saved as **UTF-8** (otherwise accented characters come out garbled). Put the file in a public folder on the server that runs **LimeSurvey**, for example `/limesurvey/assets/csv/escolas.csv`, and make sure it opens in the browser at that address.

**2. A class on the question.** In the short text question's **Display** settings, set **CSS class** to `escolaAutocomplete`. **LimeSurvey** adds that class to the question's container, and the code uses it to find the right field.

**3. A place for the code.** The manual reserves the theme's `scripts/custom.js` file for your own JavaScript. The themes that ship with **LimeSurvey** can't be edited directly, so you create your own theme based on one of them: **Configuration** > **Themes**, the three dots next to **Fruity TwentyThree** > **Theme editor** > **Extend**. In the new theme, open `custom.js`, paste the code and save. Then pick that theme in the survey settings.

## Today's code

The variable names are in Portuguese, as in the original (`campos` means fields, `lista` is list, `nome` is name).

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

Step by step:

- `ready pjax:scriptcomplete` is what the **LimeSurvey** manual uses in its own examples. `pjax:scriptcomplete` is there because the theme can change pages without reloading the browser, and a plain "page ready" only fires once.
- If the page has no field with the class, the code stops right there and doesn't even download the CSV.
- `fetch` downloads the file, and each non-empty line becomes an `<option>` inside the `<datalist>`.
- The `list` attribute connects the field to the list. `autocomplete = 'off'` turns off the browser's own history, which would otherwise compete with your suggestions.

That's it. The participant types "muni" and the browser shows the schools with "muni" in the name.

## What datalist doesn't do

It **suggests, it doesn't enforce**. People can still type a name that isn't on the list and move on. If the answer must come from the list, no exceptions, the right question type may simply be **List (Dropdown)**, and autocomplete stays for cases where "something else" is also a valid answer.

The look of the suggestions and the matching rule belong to the browser, and they vary a bit across **Chrome**, **Firefox** and **Safari**. You don't get to decide, for example, whether the search ignores accents. If you need that control, **jQuery UI** is back in the game.

## The 2019 jQuery UI version, fixed

Back then I added **jQuery UI** and **jQuery CSV** to the theme, loaded the CSV with `$.get`, turned it into an array and fed the autocomplete with it. The idea still holds, but the code had three problems I only noticed now:

- The check `if ($.find('.escolaAutocomplete .form-control'))` was always true, because `$.find` returns an array, and an empty array is truthy in JavaScript. So the CSV was downloaded on every page of the survey, whether the question was there or not. The right check is `.length`.
- `fullArray` was created without `var`, so it became a global variable (the kind of thing that works until it doesn't).
- `$.trim(item)` received a whole CSV row, which is an array, not the text. With a single column nobody noticed; with two, the name came out glued to a comma and the second column. On top of that, `$.trim` was deprecated in **jQuery** 3.5 in favor of JavaScript's own `.trim()`.

**LimeSurvey** already loads **jQuery**, so you only need to add **jQuery UI** (its JS and CSS; the current line is 1.14) and **jQuery CSV** to the theme. The fixed code:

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

`linha[0]` takes the first column of the CSV. If the name lives in another column in your file, change the number.

Passing `source` as a function is what makes the search ignore accents: `semAcento` (Portuguese for "without accents") strips the accents and lowercases both sides, so "colegio" finds "Colégio". If you pass just the list (`source: nomes`), **jQuery UI** matches case-insensitively, but accents still count.

## Which one to use

A simple list with no look-and-feel requirements: `<datalist>`, no library at all. Need accent-insensitive search, suggestions styled like the theme, or more than one piece of data per item: **jQuery UI**. Either way, the source can be a CSV, a JSON file or whatever you have; what matters in the end is turning it into a list of strings.

In 2019 I ended this post reminding you not to forget to import **jQuery**, **jQuery UI** and **jQuery CSV**. Today you can skip all three.
