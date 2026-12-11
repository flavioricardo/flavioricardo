# SEO e AEO do site e do blog — design

Aprovado pelo Flávio em 2026-12-10.

## Por quê

Sem JavaScript, a home entrega 36 palavras: o texto inteiro vive em objetos JS.
O Google renderiza, mas boa parte dos robôs de busca por IA não. A versão em
português não tem URL, o blog aponta pra um autor (`/#author`) que a home não
define e nenhum link compartilhado mostra imagem.

## Objetivos

- Home com o texto todo no HTML: inglês em `/`, português em `/pt/`.
- Um buscador ou assistente entende quem é o Flávio, a empresa e cada texto.
- Post novo continua sendo um arquivo markdown: imagem, dados estruturados e
  relacionados saem sozinhos.

## Não-objetivos

- Bloco "em resumo" no topo dos posts (mexe no texto do Flávio).
- Mudar o bloqueio de robô de treino no `robots.txt`.
- Corrigir conteúdo da home.

## Anti-objetivos

- URL ou texto de post mudar; visual da home mudar.

## Abordagens

- **Home em Jekyll (escolhida).** Um layout, dois arquivos de conteúdo. Troca a
  decisão "home em HTML único, Jekyll só pro blog".
- Só metadados: rápido, mas a home segue vazia pra IA.
- Script que gera o HTML: mantém o arquivo único, mas duplica o conteúdo.

## Desenho

- `_data/home/{en,pt}.yml` (conteúdo), `_layouts/home.html` (página),
  `_includes/home/` (CSS, JS e um wireframe por arquivo). `index.html` e
  `pt/index.html` são só front matter.
- Botão de idioma vira link. Quem já escolheu português e abre `/` vai pra
  `/pt/`, como hoje (o `localStorage.lang` continua valendo).
- O hero só fica escondido até o GSAP se houver JS, com limite de 1,5 s.
- JSON-LD: home com `WebSite`, `Person`, `Organization` e `ProfilePage`; lista
  do blog com `Blog`; post com `BlogPosting` e `BreadcrumbList`.
- Imagem 1200×630 por página, gerada no build por `scripts/og_images.py`
  (Chrome do runner), a partir do título da página já pronta. Não é versionada.
- `favicon.svg`, `favicon.ico`, `apple-touch-icon.png`.
- Post: "Continue lendo" com até 3 textos do mesmo idioma; "Atualizado em"
  quando o front matter tem `last_modified_at`.
- `/llms.txt` gerado do conteúdo; IndexNow depois do deploy, sem derrubar o
  build se falhar.
- `pages.yml` confere tudo isso antes do deploy.

Feito em cima do PR do blog em inglês (`/en/blog/`), que mexe nos mesmos layouts.
