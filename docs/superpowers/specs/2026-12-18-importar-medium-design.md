# Importar os posts do Medium para o blog — design

## Intenção

Os 5 posts do Medium (`medium.com/@flavioricardo`, 2018–2020) tiveram bom
feedback na época. Eles vêm para o blog do fmeira.dev revisados e
atualizados para o que vale em 2026, não copiados como estão.

## Decisões do Flávio

- **Data nova:** cada post sai com a data em que foi publicado aqui. O
  rodapé (`note`) diz "publicado originalmente no Medium em DD/MM/AAAA", com
  link.
- **Um por vez:** um post por PR (PT + EN no mesmo PR). O próximo só começa
  quando o Flávio pedir, sem calendário.

## Abordagens consideradas

1. Um PR com os 5 de uma vez: menos atrito, mas os 5 entram juntos no topo.
2. **Um post por PR (escolhida):** cada texto tem seus dias no topo do blog e
   do feed.
3. Datas futuras num PR só, com rebuild agendado: descartada, porque exigiria
   infraestrutura nova e mudaria a trava que barra post em inglês com data
   futura.

## Escopo de cada post

- PT em `_posts/AAAA-MM-DD-slug.md` e EN em `_english/` (mesma data, `pt:`
  apontando pro par). O inglês é adaptação: nome de tela do Windows em inglês
  e link interno para `/en/blog/`.
- `category: Desenvolvimento` (EN: `Development`), com `description`,
  `keywords` e `note`.
- Revisão técnica: conferir na documentação atual cada comando, versão e nome
  de tela antes de escrever, e trocar o que mudou. O código dos gists vem dos
  gists originais e é revisado.
- Voz: manter a estrutura e o jeito do texto original, sem reescrever do zero.
  Usar `docs/tom-de-voz.md` só para o trecho novo.
- Sem imagens: a única do Medium (Gerenciador de Credenciais, 2018) está
  velha. O passo vira texto.
- Canonical: o padrão do site (fmeira.dev). O Medium fica no ar. Pôr no topo
  da versão do Medium um link para o texto novo é ação manual do Flávio.

## Fila (minha proposta, por valor da atualização)

1. "HTTP Basic: Access denied" do GitLab no Windows: senha virou token pessoal
   e o Git Credential Manager guarda a credencial.
2. "Unable to negotiate diffie-hellman-group" no Git: restringir o algoritmo
   legado a um `Host` e explicar o risco, em vez de liberar global.
3. Importar SQL no XAMPP pela linha de comando: o `<` não funciona no
   PowerShell, e entra a alternativa.
4. Servidor estático com Node.js: `npx serve` ou `python -m http.server` no
   lugar de connect + serve-static + yarn.
5. Autocomplete no LimeSurvey: primeiro conferir se o LimeSurvey 6 já faz isso
   nativo. Se fizer, o post vira "como fazer hoje" ou sai da fila (o Flávio
   decide).

## Fora do escopo

- Mudar layout, CSS ou workflow.
- Importar comentários ou números do Medium.
