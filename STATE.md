# STATE — Portfólio (flavioricardo/flavioricardo)

**Última sessão:** 2026-12-18
**No ar:** https://fmeira.dev/ — site completo restaurado (estava temporariamente fora do ar desde 2026-09-10). O domínio, o GitHub Pages e o workflow de deploy continuam ativos; o deploy acontece automaticamente ao mergear esta branch na `main`.

## Estado atual

Site pessoal publicado no GitHub Pages via `.github/workflows/pages.yml` (Jekyll, deploy automático a cada push na `main`).

- **Conteúdo:** hero, 4 cases comerciais (iFood Order Manager, Magalu e-commerce, Ascensus 401(k), Conductor AISP + Bricks), 8 soluções sob medida (Movva Mais, Cardápio Zap, Agenda Fácil, Claru, Storyline — ex-Trajeto, agora em storyline.fmeira.dev —, Pelota, e dois clientes: Petree Partners e Seaside LNG), sobre, ferramentas, experiência completa com datas, contato.
- **Home bilíngue, texto todo no HTML:** inglês em `/`, português em `/pt/`. Conteúdo em `_data/home/{en,pt}.yml` (mesmas chaves e ordem nos dois), página em `_layouts/home.html`, CSS/JS/wireframes em `_includes/home/`. Quem já escolheu português (`localStorage.lang`) e abre `/` vai pra `/pt/`. Tema claro/escuro persiste em `localStorage.theme`.
- **SEO e AEO automáticos:** JSON-LD, `hreflang`, "Continue lendo", `/llms.txt` e imagem de compartilhamento 1200×630 (desenhada no build por `scripts/og_images.py` a partir do título, não versionada) saem sozinhos, inclusive em post novo. Texto revisado depois de publicado: pôr `last_modified_at: AAAA-MM-DD` no front matter do post (mostra "atualizado em" e atualiza sitemap e JSON-LD). Depois do deploy o workflow avisa o IndexNow (a chave é o `.txt` na raiz, pública por natureza). `scripts/check_seo.py` barra o deploy se algo disso quebrar.
- **Google Search Console:** propriedade de domínio `fmeira.dev`, com `https://fmeira.dev/sitemap.xml` enviado. Post novo entra pelo sitemap, sem pedido manual. A verificação depende do TXT `google-site-verification` no DNS: apagar o registro derruba o acesso.
- **Animações GSAP** (core + ScrollTrigger + DrawSVG via CDN) como progressive enhancement.
- **Indexável desde 2026-10-27:** sem meta robots, com `<link rel="canonical">`. O `robots.txt` libera buscadores e agentes de busca de IA (OAI-SearchBot, PerplexityBot) e bloqueia só crawler de treino (GPTBot, ClaudeBot, Google-Extended, CCBot etc.).
- **Instagram** (`@flavioricardo91`) no grid de contato. O perfil fala com público leigo (IA sem complicar), diferente do site, que fala com recrutador e cliente técnico.
- **Acessibilidade:** axe-core reporta zero violações WCAG AA nos dois temas.
- **`/pbt/` (desde 2026-11-12):** protótipo temporário de cliente, pasta gerada e copiada inteira a partir do repo do cliente (origem e detalhes ficam lá). `noindex` na página e `Disallow: /pbt/` no robots. Apagar a pasta e a linha do robots quando o site do cliente for ao ar.
- **`/cama-matrix-3-em-1-manual-montagem/` (desde 2026-11-16):** guia independente de montagem da Cama Matrix 3 em 1 (Tebarrot), indexável, com link de afiliado do Mercado Livre (`matt_word=flavioricardo91`). Fonte: artifact https://claude.ai/artifact/XL8FsmBzPYbhiYJsJ7BpZx, copiado inteiro (`index.html` + `img/`). Mudança no conteúdo: editar o artifact e recopiar, ou editar direto aqui — o artifact não sincroniza sozinho. Não está linkada na home.

- **`/blog/` (desde 2026-12-02, em Jekyll):** **post novo = um arquivo `_posts/AAAA-MM-DD-slug.md`** com front matter `layout: post`, `title`, `description`, `category` (singular; `categories` some do kicker) e, opcional, `note` (rodapé em markdown). URL sai `/blog/AAAA-MM-DD-slug/`; índice (`blog/index.html`), `/feed.xml`, `/sitemap.xml`, canonical, og e JSON-LD saem sozinhos. Rascunho em `_drafts/` (nunca publicado). Post com data futura não sai (`future: false`) e só aparece no primeiro build depois da data: não há rebuild agendado, é preciso um push. Imagens em `assets/img/blog/`. `{{ x }}` literal no texto vira vazio sem erro: usar `{% raw %}`. Página `.md` fora de `_posts/`/`_drafts/`/`_english/` é apagada antes do build, e arquivo/pasta começando com `_` ou `.` não é publicado. Layout em `_layouts/` e CSS em `assets/blog.css`, mesma identidade do site (tema lendo o mesmo `localStorage.theme`). **Todo post sai em português e inglês:** a versão em inglês é `_english/AAAA-MM-DD-slug-em-ingles.md` (mesma data), com `pt: /blog/AAAA-MM-DD-slug/` apontando pro par; layout e idioma já vêm do `_config.yml`. Sai em `/en/blog/`, com lista e feed próprios (`/en/feed.xml`); botão PT/EN e `hreflang` saem sozinhos. É adaptação, não tradução literal: nome de botão conferido na ajuda do produto em inglês, exemplo e dado brasileiro trocados, link interno pra `/en/blog/`. Sem par em inglês o build só avisa; texto em inglês com data futura quebra o build. Primeiro post: versão longa de um carrossel do Instagram, no tom dos textos do Flávio no Conversa de Sofá. **Tom de voz: `docs/tom-de-voz.md`** (lista de exemplos + traços); ler antes de escrever post, e todo exemplo novo que o Flávio mandar entra lá, sem tirar nenhum. Link "Blog" no menu da home (some em ≤480px pra não estourar o menu) e "blog" no rodapé.

## Decisões de arquitetura

- **Home e blog em Jekyll.** O `pages.yml` builda tudo com `actions/jekyll-build-pages` (em PR e na `main`, deploy só na `main`); arquivo sem front matter (`/pbt/`, cama) sai copiado igual. O passo `Check site` falha se um desses mudar no build, se a URL do post sumir ou se doc do repo (`*.md` fora de `_posts/` e `_english/`, `.claude/`, `scripts/`) chegar ao site. Sem Ruby local: o jeito de ver o resultado antes do merge é baixar o artefato do build do PR. **Antes de mergear, conferir `ci` e `build` verdes**: build vermelho na `main` não derruba o site, só pula o deploy e deixa o site velho sem aviso.
- **Identidade "folha de especificação":** grid de papel milimetrado, Archivo Black no display, IBM Plex Mono nas anotações, acento redline `#c03d17` / `#f0603c`. Cada produto é ilustrado por um wireframe desenhado em DOM (não imagem) da sua UI real.
- **GSAP degrada em silêncio:** se o CDN falhar ou o usuário pedir `prefers-reduced-motion`, a página renderiza estática e completa. O hero fica escondido por CSS (`.anim`) só até o script rodar, com limite de 1,5 s.
- **Produtos não lançados** aparecem com o domínio futuro borrado (`filter: blur`, `aria-hidden`) e o link desabilitado como SOON/EM BREVE.
- **Fontes pelo Google Fonts** (único recurso render-blocking).
- **Cuidado com colisão de classe nos wireframes.** As classes dos wireframes são genéricas (`.card`, `.hero`, `.item`) e vivem na mesma folha do site. `.w-serv .hero` herdou o `padding` do `.hero` da página e esticou o frame de 130px para 288px; virou `.headline`. Ao criar wireframe novo, conferir se o nome já existe na folha antes de usar.
- **Trabalho de cliente descreve resultado, não infra do cliente.** O card do Seaside LNG conta o que a seção Ports Of Service resolveu (mapa de 20 portos refeito para mobile, botões acessíveis por teclado, mapa que acompanha a lista). Detalhe de infraestrutura e segurança de cliente não entra no card nem neste repo (público): vive no repo do próprio cliente.
- **Sem artifact de pré-visualização.** A revisão de qualquer mudança acontece no site publicado (https://fmeira.dev/) depois do merge; o artifact que existiu durante a construção foi descontinuado a pedido do Flávio em 2026-07-30.
- **NUNCA linkar `agenda-facil.app`.** O domínio antigo saiu das mãos do Flávio e hoje serve o **Omnily**, produto de terceiro, com tela de login na raiz (confirmado no navegador em 2026-09-17). O Agenda Fácil vive em `agendafacil.fmeira.dev`.

## Pendências

- [ ] **[humano] Decidir quando tirar o Agenda Fácil do SOON** — https://agendafacil.fmeira.dev/. O domínio no card passou a ser `agendafacil.fmeira.dev`, que já serve landing completa (agendamento por link, lembrete no WhatsApp, sinal via Pix contra no-show) com cadastro aberto. O Flávio decidiu em 2026-09-17 manter o card como SOON mesmo assim; quando liberar, é desborrar o domínio e ligar o link. | Bloqueia: 1 dos 6 produtos não pode ser visitado por quem lê o site. | Aberta desde: 2026-07-30 (sessão 1)
- [ ] **[humano] Linkar no Medium o texto novo do GitLab** — depois do merge, editar https://medium.com/@flavioricardo/solu%C3%A7%C3%A3o-http-basic-access-denied-do-gitlab-no-windows-4b00678cb148 e pôr no topo um link pra https://fmeira.dev/blog/2026-12-18-gitlab-http-basic-access-denied-windows/ (repetir a cada post importado). | Bloqueia: quem chega pelo Medium lê a versão de 2018. | Aberta desde: 2026-12-18

## Próximos passos (opcionais, não bloqueiam)

- **Importar os 4 posts restantes do Medium**, um por PR, quando o Flávio pedir: diffie-hellman, XAMPP, servidor Node, LimeSurvey. Regras e fila em `docs/superpowers/specs/2026-12-18-importar-medium-design.md`.
- **Bloco "em resumo" no topo dos posts** — resposta curta que assistente de IA consegue citar; ficou de fora por mexer no texto do Flávio.
- **Depoimento de cliente ou colega** (uma frase, nome e cargo) nos cases de "Trabalho em escala" — a prova social que nenhum wireframe substitui.

## Threads abertas em outros repositórios

- **Página de login sem link de volta para a landing** — mencionado em 2026-07-30 sobre um dos produtos (provavelmente Cardápio Zap ou Movva Mais); a mensagem foi interrompida antes de identificar qual. Precisa de acesso ao repositório do produto para resolver.
