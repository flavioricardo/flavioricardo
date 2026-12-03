# Blog em Jekyll Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Migrar `/blog/` de HTML solto pra Jekyll: post = markdown, layout/índice/SEO/RSS/sitemap gerados.

**Architecture:** `actions/jekyll-build-pages` builda a raiz do repo em `_site/`; arquivos sem front matter (home, `/pbt/`, cama) passam como estáticos. Build roda em PR e na `main`; deploy só na `main`. Um passo de checagem no build pina as URLs e exclusões.

**Tech Stack:** Jekyll (gem `github-pages`, via action), kramdown, `jekyll-feed`, `jekyll-sitemap`, `jekyll-seo-tag`, GitHub Actions.

**Spec:** `docs/superpowers/specs/2026-12-02-blog-jekyll-design.md`

## Global Constraints

- URL do post atual: `/blog/2026-12-02-perigos-e-cuidados-no-uso-de-ia/` (link do Instagram).
- `url: https://fmeira.dev`; idioma `pt-BR`; autor "Flávio Meira".
- Publicado nunca contém `STATE.md`, `CLAUDE.md`, `README.md`, `docs/`, `.claude/`.
- Visual do blog igual ao de hoje (tokens, fontes, tema claro/escuro via `localStorage.theme`).
- Sem Ruby local: a verificação é o build do PR no Actions.

## Review Focus

- Passo de limpeza apagando `_posts/*.md` antes do build → blog vazio sem erro. Checagem: o HTML do post existe em `_site`.
- `/pbt/` (noindex) indo pro `sitemap.xml`. Checagem: `sitemap.xml` não contém `/pbt/`.
- Liquid tentando processar arquivo existente: só arquivos com front matter passam por Liquid; nenhum existente tem. Checagem: `_site/index.html` idêntico ao `index.html` do repo.
- Post futuro com `{{` no texto (exemplo de código) quebrando build: documentar `{% raw %}` na nota de STATE.md.
- `_drafts/` publicado por engano: o build do Pages não usa `--drafts`. Checagem: nenhum `_site/**/` com slug de draft (sem draft no repo agora; nada a pinar).

---

### Task 1: Build Jekyll no workflow, sem mudar o site

**Files:**
- Create: `_config.yml`
- Modify: `.github/workflows/pages.yml`

**Interfaces:**
- Produces: `_site/` gerado em todo PR; passo `Check site` que as próximas tasks estendem.

- [ ] **Step 1:** `_config.yml` com `title: Flávio Meira`, `description` (a lede do índice), `url: https://fmeira.dev`, `lang: pt-BR`, `author: Flávio Meira`, `timezone: America/Sao_Paulo`, `permalink: /blog/:year-:month-:day-:title/`, `plugins: [jekyll-feed, jekyll-sitemap, jekyll-seo-tag]`, `defaults` com `sitemap: false` no path `pbt`.
- [ ] **Step 2:** `pages.yml`: `on` ganha `pull_request`; job `build` (checkout → limpeza → `actions/jekyll-build-pages@v1` source `.` destination `./_site` → `Check site` → `upload-pages-artifact@v3` com `path: _site`); job `deploy` com `needs: build`, `if: github.ref == 'refs/heads/main'`, environment `github-pages`, `configure-pages` + `deploy-pages`. Limpeza: `rm -rf .claude` e `find . -name '*.md' -not -path './.git/*' -not -path './_posts/*' -not -path './_drafts/*' -delete`.
- [ ] **Step 3:** `Check site` (bash, `set -e`): `cmp index.html _site/index.html`; `test -f _site/pbt/index.html`; `test -f _site/robots.txt`; `! test -e _site/STATE.md`; `! test -e _site/CLAUDE.md`; `! test -e _site/README.md`; `! test -e _site/docs`; `! test -e _site/.claude`.
- [ ] **Step 4:** Commit, push, abrir PR draft. Expected: job `build` verde, `deploy` skipped.

### Task 2: Layout, índice e post em markdown

**Files:**
- Create: `_layouts/default.html`, `_layouts/post.html`, `assets/blog.css`, `_posts/2026-12-02-perigos-e-cuidados-no-uso-de-ia.md`
- Modify: `blog/index.html`, `robots.txt`, `.github/workflows/pages.yml` (Check site)
- Delete: `blog/2026-12-02-perigos-e-cuidados-no-uso-de-ia/index.html`

**Interfaces:**
- Consumes: `_config.yml` da Task 1.
- Produces: front matter de post = `title`, `description`, `category`; layout `post`.

- [ ] **Step 1: estender `Check site`** com: `test -f _site/blog/2026-12-02-perigos-e-cuidados-no-uso-de-ia/index.html`; `grep -q 'IA não é cofre' _site/blog/index.html`; `grep -q 'href="/blog/2026-12-02-perigos-e-cuidados-no-uso-de-ia/"' _site/blog/index.html`; `grep -q '<entry>' _site/feed.xml`; `grep -q 'fmeira.dev/blog/2026-12-02' _site/sitemap.xml`; `! grep -q '/pbt/' _site/sitemap.xml`; `grep -q '"@type":"BlogPosting"' _site/blog/2026-12-02-perigos-e-cuidados-no-uso-de-ia/index.html`; `grep -q 'rel="canonical" href="https://fmeira.dev/blog/2026-12-02-perigos-e-cuidados-no-uso-de-ia/"' ` no mesmo arquivo.
- [ ] **Step 2:** `assets/blog.css`: união do `<style>` das duas páginas atuais, sem duplicata.
- [ ] **Step 3:** `_layouts/default.html`: head das páginas atuais com `{% seo %}` no lugar das metas manuais, `{% feed_meta %}`, `<link rel="stylesheet" href="/assets/blog.css">`, script inline de tema; header com marca e botão TEMA; `{{ content }}`; script do botão de tema.
- [ ] **Step 4:** `_layouts/post.html` (`layout: default`): `<article>` com kicker `Blog · {{ page.category }}`, h1, linha `Por Flávio Meira · <time datetime="{{ page.date | date: '%Y-%m-%d' }}">{{ page.date | date: '%d/%m/%Y' }}</time> · {{ content | number_of_words | divided_by: 200 | at_least: 1 }} min de leitura`, `{{ content }}`, rodapé com link do índice e da home.
- [ ] **Step 5:** post em markdown: front matter `layout: post`, `title`, `description`, `category: Inteligência artificial`; parágrafo lede como `{: .lede}`; `.swap` e `.checklist` como HTML; rodapé do Instagram como parágrafo final. Apagar o HTML antigo.
- [ ] **Step 6:** `blog/index.html` com front matter (`layout: default`, `title: Blog`, `description`) e `{% for post in site.posts %}` gerando os `<li>` no formato atual.
- [ ] **Step 7:** `robots.txt`: `Sitemap: https://fmeira.dev/sitemap.xml`.
- [ ] **Step 8:** Commit, push. Expected: `build` verde. Conferir artefato baixado: post e índice renderizam igual aos de produção (tema claro/escuro, 390px e 1280px).

### Task 3: Documentar o fluxo

**Files:**
- Modify: `STATE.md` (entrada `/blog/` e "Decisões de arquitetura")

- [ ] **Step 1:** Entrada `/blog/`: post novo = `_posts/AAAA-MM-DD-slug.md` com `title`/`description`/`category`; rascunho em `_drafts/`; imagens em `assets/img/blog/`; `{% raw %}` pra `{{` literal; RSS em `/feed.xml`. "HTML único, zero build" vira "Jekyll só pro blog; resto passa como estático".
- [ ] **Step 2:** Commit, push, code-review, PR pronto pra review.
