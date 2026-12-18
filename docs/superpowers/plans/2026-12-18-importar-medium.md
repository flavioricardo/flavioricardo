# Importar posts do Medium — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Publicar, um por PR, os 5 posts do Medium revisados para 2026, em PT e EN.

**Architecture:** Cada post é um par de arquivos Markdown (`_posts/` + `_english/`) que o Jekyll do GitHub Pages já sabe publicar. Não muda layout, CSS nem workflow. As Tasks 1 a 4 fecham o primeiro post (GitLab). Os posts seguintes repetem as Tasks 1 a 4 com o texto da fila.

**Tech Stack:** Jekyll (`actions/jekyll-build-pages`), kramdown, `scripts/check_seo.py`.

**Spec:** `docs/superpowers/specs/2026-12-18-importar-medium-design.md`

## Global Constraints

- Data do arquivo = dia em que o PR é aberto. Nunca data futura (texto em inglês com data futura quebra o build).
- Front matter PT: `layout: post`, `title`, `description`, `category: Desenvolvimento`, `keywords`, `note`. EN: `pt: /blog/AAAA-MM-DD-slug/`, `category: Development`, sem `layout`.
- `note` PT: "Versão revisada e atualizada de um texto que publiquei no [Medium](URL) em DD/MM/AAAA." EN: o equivalente, com data `Mon D, YYYY`.
- Sem imagens. Sem detalhe de cliente (o repo é público).
- `{{` literal em bloco de código pede `{% raw %}`.
- Comando com PowerShell e Git Bash separados quando a sintaxe muda.

## Review Focus

- Nome de tela do Windows: em PT, "Gerenciador de Credenciais" e "Credenciais do Windows". Em EN, "Credential Manager" e "Windows Credentials". Conferir na doc da Microsoft.
- Comando que roda num shell e quebra no outro (`printf` pipe vs PowerShell): testar localmente no Windows quando for seguro.
- Comando que apaga credencial: deixar claro que só apaga a credencial daquele host.
- URL do Medium com acento percent-encoded na `note`: o link precisa abrir.
- `.lede` na primeira linha, como nos posts existentes.

---

### Task 1: Pesquisa do estado atual (post GitLab)

- [ ] Conferir na doc do GitLab: senha de conta x token pessoal no clone HTTPS (2FA, escopos `read_repository`/`write_repository`).
- [ ] Conferir na doc do Git Credential Manager: onde guarda no Windows e comando para apagar (`git credential-manager erase` / `git credential reject`).
- [ ] Anotar URL das fontes para citar no texto.

### Task 2: Post PT

**Files:** Create `_posts/2026-12-18-gitlab-http-basic-access-denied-windows.md`

- [ ] Reescrever partindo do original: abertura pessoal mantida. Caminho pela tela do Gerenciador de Credenciais mantido. Novo: comando de terminal, token pessoal no lugar de senha e o que mudou de 2018 pra cá.
- [ ] Ler o arquivo de volta e conferir front matter + `.lede`.

### Task 3: Post EN

**Files:** Create `_english/2026-12-18-gitlab-http-basic-access-denied-windows.md`

- [ ] Adaptar (não traduzir literal): nomes de tela em inglês, link interno `/en/blog/`.

### Task 4: Entrega

- [ ] Commit (spec, plano, posts), push, PR.
- [ ] Aguardar `ci` e `build` verdes.
- [ ] Rodar `code-review` e corrigir o que ele achar.
- [ ] Registrar no corpo do PR o que o review achou e como foi verificado.
- [ ] STATE.md: anotar os posts restantes da fila em "Próximos passos" e a pendência `[humano]` do link no Medium.
