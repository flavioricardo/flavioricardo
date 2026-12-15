---
layout: post
title: "Do Figma ao WordPress: meu fluxo com Elementor e MCP, do token ao cache"
description: "Como eu trabalho entre o Figma e o WordPress com Elementor e MCP: onde cada medida mora, como gravar sem corromper a página, as armadilhas de CSS e a ordem de limpar o cache."
category: Desenvolvimento
keywords: WordPress, Elementor, Figma, MCP, Model Context Protocol, WP-CLI, design tokens, CSS, cache, acessibilidade, desenvolvimento web
last_modified_at: 2026-12-15
note: "Esse texto é pra quem desenvolve. Os sites e produtos prontos estão na [página inicial](/pt/)."
---

O Figma dizia 36 pixels de margem. O navegador dizia 52. No painel do Elementor não tinha nada errado, e mesmo assim a conta não fechava. Esse texto é sobre como eu trabalho entre o Figma e o WordPress, com MCP no meio, e é pra quem também já caçou 16 pixels que ninguém sabe de onde vieram.
{: .lede}

Já aviso que esse aqui foge do padrão do blog, é papo de desenvolvedor. Se você chegou procurando um site, e não como ele é feito por dentro, os [trabalhos prontos](/pt/) são uma leitura bem melhor (sem `wp_slash` nenhum, prometo).

Ficou? Então vou ser honesto: as etapas são as de qualquer projeto. Ler o layout, montar, medir, conferir. O que eu quero mostrar é onde cada informação mora, e em que ponto costuma "dar ruim".

## As três peças

O **Figma** é a fonte da medida. Se o número não está lá, ele não existe. O **WordPress com Elementor** é onde a página vive de verdade, com tema, plugin, cache e tudo o que o layout não conta.

E o **MCP** (_Model Context Protocol_) é um protocolo aberto que padroniza como um cliente consulta as ferramentas e os dados de outro sistema. Pra quem vem de API, a ideia não assusta: tem um servidor, uma lista de ferramentas e um cliente que chama cada uma. O Figma tem o servidor dele. O WordPress tem o **MCP Adapter**, o pacote oficial que expõe as _abilities_ do site.

Do lado do Figma, são quatro as ferramentas que eu mais consulto:

| Ferramenta | O que eu leio nela |
|---|---|
| `get_metadata` | Posição e tamanho de cada camada |
| `get_variable_defs` | Variáveis de cor, texto e espaço |
| `get_design_context` | O detalhe do nó: fonte, entrelinha, raio, _padding_ |
| `get_screenshot` | A imagem do _frame_, pra comparar no fim |

Dá pra ver esses mesmos números no Dev Mode, que fique claro. E um cuidado: o `get_design_context` devolve código de referência, em **React** com **Tailwind** por padrão. Esse código não vai pro Elementor. Eu leio os valores e deixo o resto lá.

## Antes da primeira tela, o ambiente

Nenhuma seção começa antes desses quatro itens:

- **Nada de produção.** Clone local ou _staging_, com um _backup_ que eu sei restaurar.
- **Usuário próprio pro MCP**, com senha de aplicação só dele e a menor permissão que resolve. Editor, não Administrador.
- **Credencial fora do Git.** O arquivo de configuração entra no `.gitignore` antes do primeiro _commit_.
- **Teste de escrita.** Crio uma página de rascunho, edito, leio de volta e apago.

Esse último parece exagero, mas tem motivo. No WordPress as _abilities_ são privadas por padrão, então é bem comum o servidor conectar, listar tudo bonitinho e só deixar ler. Melhor descobrir isso num rascunho do que no meio da home.

Quando o MCP só lê, quem grava é o **WP-CLI**. O Elementor guarda a árvore da página em JSON, num _post meta_ chamado `_elementor_data`, e dá pra editar com um `wp eval-file`:

```php
$id   = 42;
$json = get_post_meta( $id, '_elementor_data', true );

// Cópia antes de mexer, fora da pasta pública.
$copia = "/backups/pagina-$id-" . time() . '.json';
if ( ! file_put_contents( $copia, $json ) ) {
	WP_CLI::error( 'Sem cópia, nada foi gravado.' );
}

$dados = json_decode( $json, true );
if ( ! is_array( $dados ) ) {
	WP_CLI::error( 'JSON inválido, nada foi gravado.' );
}

// Muda só o que precisa em $dados.

$json = wp_json_encode( $dados );
update_post_meta( $id, '_elementor_data', wp_slash( $json ) );
```

Repara em duas coisas. Na cópia, por motivos óbvios. E no `wp_slash` do fim: o `update_post_meta` tira as barras invertidas do que recebe, e JSON sem barra invertida é JSON quebrado. Sem ele a página costuma abrir em branco no editor (e aí você vai gostar de ter feito a cópia).

## Token primeiro, tela depois

A vontade é abrir o Elementor e sair arrastando. Eu seguro e faço o mapa antes:

| No Figma | No Elementor |
|---|---|
| Variável de cor | Cor global |
| Estilo de texto | Fonte global |
| Largura do _frame_ de conteúdo | Largura do conteúdo, nas configurações do site |
| _Frame_ de celular | _Breakpoint_, com valores próprios |

Duas pegadinhas aqui. A primeira: quando um título usa a fonte global, o campo de tipografia dele fica vazio no JSON, porque o vínculo mora em outra chave, a `__globals__`. Quem lê só o campo acha que o título está sem estilo e escreve o valor na mão, e pronto, o global parou de valer ali.

A segunda é a fonte. Se ela está instalada na sua máquina, a página fica linda mesmo sem carregar nada (o bom e velho "na minha máquina funciona"). Eu confiro deslogado, na aba de rede, se o arquivo da fonte veio mesmo.

## Uma seção por vez

Com o mapa pronto, a página sai em fatias, sempre na mesma ordem:

1. Leio o _frame_ de desktop e o de celular, cada um como um layout separado.
2. Monto a seção usando os globais, sem cor nem fonte solta.
3. Limpo o cache.
4. Meço nas duas larguras de referência.
5. Só então passo pra próxima.

O item 1 merece um aparte: **o celular não é o desktop espremido**. No Figma a grade muda, o cartão muda, às vezes até a cor de fundo muda. Quem trata o celular como "o que sobrar" acaba remendando com `@media` até não saber mais qual regra ganha.

## Afinal, cadê os 16 pixels?

Lembra da margem lá do começo, 36 no Figma e 52 na tela? No _container_ clássico do Elementor, o modo _boxed_ cria dois elementos: o de fora, com a classe `elementor-element`, e o de dentro, o `.e-con-inner`. O espaçamento do painel mora no de dentro. E tinha mais 16 no de fora. Os dois **somam**.

Dá pra ver no console:

```js
const fora = document.querySelector('.elementor-element-abc1234');
const dentro = fora.querySelector(':scope > .e-con-inner');

[fora, dentro].map((el) => getComputedStyle(el).paddingLeft);
// ['16px', '36px']
```

Essa não é a única. Outras que eu deixo anotadas:

- **Ícone de traço não se pinta com `fill`.** Seta e _check_ costumam ser caminhos abertos, desenhados com `stroke`. Se você põe `fill`, a seta vira uma mancha. Confere também o `:hover`, que é onde ela se esconde.
- **`gap` conta filho fechado.** Um item de sanfona com altura zero ainda ocupa a vez dele no espaçamento. Altura zero não é `display: none`.
- **Vírgula não distribui.** Em `.a, .b, .c .texto`, o `.texto` só vale pro último. O sintoma clássico é o ajuste funcionar só no terceiro cartão.
- **`transform` em elemento animado.** Se o Elementor usa `transform` pra abrir o menu, centralizar com `translate` briga com a animação. Centraliza com margem.

Transformei essa lista numa skill aberta pro Claude, a [elementor-from-figma](https://github.com/flavioricardo/elementor-from-figma): ela monta a página, mede contra o layout e anota o que não bateu.

## O cache, sempre ele

"Aqui ainda está igual." Se você já ouviu essa frase com a correção aberta na sua frente, sabe do que eu estou falando. Antes de voltar pro CSS, vale descobrir **qual página a pessoa está recebendo**. O Elementor guarda o CSS compilado, o _plugin_ de cache guarda o HTML inteiro, e às vezes tem uma CDN por cima dos dois.

A ordem é de dentro pra fora:

```bash
wp elementor flush-css

# Agora o purge do plugin de cache de página e da CDN, se houver.

# Duas visitas na URL limpa, olhando o cabeçalho.
curl -s -o /dev/null -D - https://staging.example.com/contato/
curl -s -o /dev/null -D - https://staging.example.com/contato/
```

O detalhe é a tal "URL limpa". Muita gente testa com `?v=2` no fim, só que boa parte dos _plugins_ ignora o cache quando vê um parâmetro. Você enxerga a versão nova, todo mundo continua vendo a velha.

## Medir primeiro, olhar depois

Pra dar uma seção por encerrada, eu começo pelo número. O `getBoundingClientRect` me diz posição e tamanho de cada bloco, e comparo com o que veio do Figma. Depois vem a imagem, a captura da página do lado da captura do _frame_, em desktop e celular.

Duas conferências que não dá pra pular:

- **A outra largura e uma página irmã.** Ajuste no celular quebra o desktop com uma facilidade impressionante, e CSS compartilhado quebra a página em que você nem mexeu.
- **O teclado.** Se o componente é seu (sanfona, janela, cartão que vira), ele precisa abrir com Enter. Se for uma janela, precisa também fechar com Esc e devolver o foco pra onde estava. Fazer isso junto com o componente é bem mais tranquilo do que voltar depois.

E quando a mudança não devia mexer no visual, como um ajuste de acessibilidade, comparo a captura de antes e a de depois pixel a pixel. Se mudou alguma coisa, alguma coisa está errada.

<div class="checklist">
  <h3>Antes de subir</h3>
  <ul>
    <li>Tem backup do destino, e eu sei restaurar?</li>
    <li>O usuário do MCP foi removido ou rebaixado?</li>
    <li>Os mu-plugins foram junto? (Eles não fazem parte do tema.)</li>
    <li>Sobrou URL do ambiente local em widget de HTML ou CSS personalizado?</li>
    <li>Os arquivos de uploads que eu editei foram copiados?</li>
    <li>Cache limpo e página conferida deslogado?</li>
  </ul>
</div>

## E vale pra todo mundo?

Se o projeto já tem um arquivo de Figma organizado, com variáveis e _frame_ de celular, esse fluxo encaixa bem. Agora se o layout é uma imagem colada num _frame_ só, nem começa pelo servidor e pela configuração: a medida que você precisa não está lá, e o papo é com quem desenhou.

E se `.e-con-inner` era novidade pra você até dez parágrafos atrás, meu conselho é começar por aí. Protocolo nenhum explica por que 16 mais 36 dá 52. Quem explica é a aba **Computed** do navegador, certo?
