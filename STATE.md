# STATE — Portfólio (flavioricardo/flavioricardo)

**Última sessão:** 2026-11-16 (sessão 6)
**No ar:** https://fmeira.dev/ — site completo restaurado (estava temporariamente fora do ar desde 2026-09-10). O domínio, o GitHub Pages e o workflow de deploy continuam ativos; o deploy acontece automaticamente ao mergear esta branch na `main`.

## Estado atual

**De volta ao ar em 2026-09-11.** `index.html` restaurado a partir do commit `012b928` (o mesmo estado anterior ao placeholder), via `git checkout 012b928 -- index.html`. Tudo abaixo descreve o site completo.

Site pessoal completo em um único `index.html` sem dependências de build, publicado no GitHub Pages via `.github/workflows/pages.yml` (deploy automático a cada push na `main`). 12 PRs mesclados na sessão 1, último deploy verde (run #13, commit `9e15878`).

- **Conteúdo:** hero, 4 cases comerciais (iFood Order Manager, Magalu e-commerce, Ascensus 401(k), Conductor AISP + Bricks), 8 soluções sob medida (Movva Mais, Cardápio Zap, Agenda Fácil, Claru, Storyline — ex-Trajeto, agora em storyline.fmeira.dev —, Pelota, e dois clientes: Petree Partners e Seaside LNG), sobre, ferramentas, experiência completa com datas, contato.
- **Bilíngue PT/EN** e **tema claro/escuro**, ambos com persistência em localStorage.
- **Animações GSAP** (core + ScrollTrigger + DrawSVG via CDN) como progressive enhancement.
- **Indexável desde 2026-10-27:** sem meta robots, com `<link rel="canonical">`. O `robots.txt` libera buscadores e agentes de busca de IA (OAI-SearchBot, PerplexityBot) e bloqueia só crawler de treino (GPTBot, ClaudeBot, Google-Extended, CCBot etc.).
- **Instagram** (`@flavioricardo91`) no grid de contato. O perfil fala com público leigo (IA sem complicar), diferente do site, que fala com recrutador e cliente técnico.
- **Acessibilidade:** axe-core reporta zero violações WCAG AA nos dois temas.
- **`/pbt/` (desde 2026-11-12):** protótipo pra cliente (PBT Land & Minerals, via Petree Partners) hospedado aqui por falta de login na Vercel: cópia da página Our Assets do staging da PBT com o palco interativo "eagle stage". Pasta gerada por `python -I spike/build-artifact.py` no repo `pbt-land-minerals` (`spike/dist-jen`), copiada inteira; `noindex` na página e `Disallow: /pbt/` no robots. Apagar quando o site da PBT for ao ar.
- **`/cama-matrix-3-em-1-manual-montagem/` (desde 2026-11-16):** guia independente de montagem da Cama Matrix 3 em 1 (Tebarrot), indexável, com link de afiliado do Mercado Livre (`matt_word=flavioricardo91`). Fonte: artifact https://claude.ai/artifact/XL8FsmBzPYbhiYJsJ7BpZx, copiado inteiro (`index.html` + `img/`). Mudança no conteúdo: editar o artifact e recopiar, ou editar direto aqui — o artifact não sincroniza sozinho. Não está linkada na home.

- **`/blog/` (desde 2026-12-02):** artigos como páginas HTML soltas em `blog/AAAA-MM-DD-slug/index.html`, mesma identidade visual do site (tokens e fontes copiados, tema claro/escuro lendo o mesmo `localStorage.theme`). Primeiro post: `2026-12-02-perigos-e-cuidados-no-uso-de-ia`, versão longa de um carrossel do Instagram, escrito no tom dos textos do Flávio no Conversa de Sofá (1ª pessoa, conversa, apartes entre parênteses). Índice em `blog/index.html` (lista à mão, mais recente no topo: **post novo = acrescentar um `<li>` lá**). Link "Blog" no menu da home (some em ≤480px pra não estourar o menu) e "blog" no rodapé.

## Decisões de arquitetura

- **HTML único, zero build.** Conteúdo e i18n vivem em objetos JS dentro do próprio arquivo; o Pages serve a raiz do repositório direto.
- **Identidade "folha de especificação":** grid de papel milimetrado, Archivo Black no display, IBM Plex Mono nas anotações, acento redline `#c03d17` / `#f0603c`. Cada produto é ilustrado por um wireframe desenhado em DOM (não imagem) da sua UI real.
- **GSAP degrada em silêncio:** se o CDN falhar ou o usuário pedir `prefers-reduced-motion`, a página renderiza estática e completa. Os ScrollTriggers são recriados a cada troca de tema/idioma porque o render reconstrói o DOM.
- **Produtos não lançados** aparecem com o domínio futuro borrado (`filter: blur`, `aria-hidden`) e o link desabilitado como SOON/EM BREVE.
- **Fontes pelo Google Fonts** (único recurso render-blocking).
- **Cuidado com colisão de classe nos wireframes.** As classes dos wireframes são genéricas (`.card`, `.hero`, `.item`) e vivem na mesma folha do site. `.w-serv .hero` herdou o `padding` do `.hero` da página e esticou o frame de 130px para 288px; virou `.headline`. Ao criar wireframe novo, conferir se o nome já existe na folha antes de usar.
- **Trabalho de cliente descreve resultado, não infra do cliente.** O card do Seaside LNG conta o que a seção Ports Of Service resolveu (mapa de 20 portos refeito para mobile, botões acessíveis por teclado, mapa que acompanha a lista). Ficou de fora, de propósito, que a produção do cliente não tem SSH nem WP-CLI e bloqueia PHP arbitrário — isso é postura de segurança deles, não vitrine minha. O detalhe vive no STATE.md do `seasidelngcom`.
- **Sem artifact de pré-visualização.** A revisão de qualquer mudança acontece no site publicado (https://fmeira.dev/) depois do merge; o artifact que existiu durante a construção foi descontinuado a pedido do Flávio em 2026-07-30.
- **NUNCA linkar `agenda-facil.app`.** O domínio antigo saiu das mãos do Flávio e hoje serve o **Omnily**, produto de terceiro, com tela de login na raiz (confirmado no navegador em 2026-09-17). O Agenda Fácil vive em `agendafacil.fmeira.dev`.

## Pendências

- [ ] **[humano] Decidir quando tirar o Agenda Fácil do SOON** — https://agendafacil.fmeira.dev/. O domínio no card passou a ser `agendafacil.fmeira.dev`, que já serve landing completa (agendamento por link, lembrete no WhatsApp, sinal via Pix contra no-show) com cadastro aberto. O Flávio decidiu em 2026-09-17 manter o card como SOON mesmo assim; quando liberar, é desborrar o domínio e ligar o link. | Bloqueia: 1 dos 6 produtos não pode ser visitado por quem lê o site. | Aberta desde: 2026-07-30 (sessão 1)
- [ ] **[humano] Cadastrar fmeira.dev no Google Search Console e pedir indexação** — https://search.google.com/search-console → Adicionar propriedade → Prefixo do URL `https://fmeira.dev/` → verificar por registro TXT no DNS (se escolher meta tag, passar o código pro Claude colocar no `<head>` via PR) → Inspeção de URL → Solicitar indexação. | Bloqueia: o site só aparece no Google quando o crawler achar sozinho (semanas). | Aberta desde: 2026-10-27 (sessão 5)

## Próximos passos (opcionais, não bloqueiam)

- **Conteúdo estático no HTML** — hoje todo texto vem do JS; sem JavaScript a página é um esqueleto. Servir o EN estático e deixar o JS só trocar idioma é o refactor de resiliência que ficou de fora da auditoria.
- **`og:image`** — o preview de link mostra título e descrição, mas sem imagem.
- **Depoimento de cliente ou colega** (uma frase, nome e cargo) nos cases de "Trabalho em escala" — a prova social que nenhum wireframe substitui.

## Threads abertas em outros repositórios

- **Página de login sem link de volta para a landing** — mencionado em 2026-07-30 sobre um dos produtos (provavelmente Cardápio Zap ou Movva Mais); a mensagem foi interrompida antes de identificar qual. Precisa de acesso ao repositório do produto para resolver.
