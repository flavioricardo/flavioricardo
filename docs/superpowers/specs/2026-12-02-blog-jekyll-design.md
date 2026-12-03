# Blog em Jekyll — design

Aprovado pelo Flávio em 2026-12-02.

## Por quê

O `/blog/` nasceu em HTML solto: cada post é uma página completa com tokens,
fontes e meta copiados à mão, e o índice é uma lista de `<li>` mantida à mão.
O Flávio quer o funcionamento tecnicamente correto e pronto pra mais posts.

## Objetivos

- Post novo = um arquivo markdown em `_posts/`; layout, índice, SEO, RSS e
  sitemap saem sozinhos.
- Rascunho em `_drafts/`, nunca publicado.
- Erro de build aparece no PR, antes do merge.

## Não-objetivos

- CMS visual (Pages CMS etc.): dá pra somar depois sem mexer no blog.
- Mexer na home (`index.html`), em `/pbt/` ou na página da cama.

## Anti-objetivos (falha mesmo que funcione)

- URL do post atual mudar: o link do Instagram aponta pra
  `/blog/2026-12-02-perigos-e-cuidados-no-uso-de-ia/`.
- Visual do blog mudar.
- Voltar a publicar `STATE.md`, `CLAUDE.md`, `README.md`, docs ou `.claude/`.

## Restrições

- GitHub Pages por Actions, plano Free, repo público.
- Sem Ruby local: build validado no GitHub Actions.
- Nenhum arquivo existente começa com `_` nem tem front matter: passam pelo
  Jekyll como arquivo estático, sem mudança.

## Abordagens

- **Jekyll via `actions/jekyll-build-pages` (escolhida).** Sem Gemfile nem
  Ruby local; `jekyll-feed`, `jekyll-sitemap` e `jekyll-seo-tag` já vêm
  na lista do GitHub Pages.
- Script próprio (Python) que gera índice e RSS a partir dos HTML:
  descartado, é código a manter pra fazer o que o Jekyll já faz.
- Ficar em HTML e só extrair o CSS: descartado, índice e RSS continuam à mão.

## Desenho

- `_config.yml`: `url: https://fmeira.dev`, `lang: pt_BR`, autor, permalink
  dos posts `/blog/:year-:month-:day-:title/`, plugins feed/sitemap/seo-tag.
- `_layouts/default.html`: head (tokens, fontes, script de tema, `{% seo %}`,
  link do feed), header com botão de tema, script do tema.
- `_layouts/post.html`: kicker com categoria, h1, linha "Por · data · N min de
  leitura" (palavras ÷ 200), conteúdo, rodapé com volta pro índice.
- `assets/blog.css`: CSS hoje repetido nas duas páginas.
- `blog/index.html` com front matter, lista `site.posts` (mais recente no topo).
- Post atual convertido pra `_posts/2026-12-02-perigos-e-cuidados-no-uso-de-ia.md`;
  blocos `.swap` e `.checklist` ficam em HTML dentro do markdown.
- `/feed.xml` e `/sitemap.xml`; linha `Sitemap:` no `robots.txt`; `/pbt/` fora
  do sitemap.
- `pages.yml`: job de build em PR e na `main`; deploy só na `main`. O passo que
  apaga `.md` e `.claude` antes do build continua, poupando `_posts/` e
  `_drafts/` (senão apagaria os posts).
- Imagens em `assets/img/blog/` quando aparecer a primeira.

## Fica com quem constrói

- Como excluir `/pbt/` do sitemap (front matter default ou `exclude` do
  plugin): conferir no `sitemap.xml` gerado.
- Detalhe de marcação do markdown do post, desde que o HTML final seja
  equivalente ao atual.
