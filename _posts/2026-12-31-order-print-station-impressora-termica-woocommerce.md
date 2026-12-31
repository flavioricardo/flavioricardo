---
layout: post
title: "Pedido do WooCommerce direto na impressora térmica, sem mensalidade: fiz um plugin"
description: "O Order Print Station imprime o pedido novo do WooCommerce na impressora térmica que a loja já tem, direto do navegador. É grátis, sem conta e sem nuvem. Veja como funciona, o que você precisa e o que ele não faz."
category: Desenvolvimento
keywords: WooCommerce, impressora térmica, comanda, imprimir pedido, plugin WordPress, Bluetooth, RawBT, 58 mm, 80 mm, cozinha, restaurante, Order Print Station
note: "O Order Print Station é grátis e tem código aberto. Outros produtos e trabalhos estão na [página inicial](/pt/)."
---

O pedido entrou no site, o cliente pagou, e a cozinha não sabe de nada. Alguém precisa ver o e-mail, abrir o painel e gritar lá pra dentro. Pra resolver esse pedaço do caminho eu fiz um _plugin_ pra **WooCommerce**, o **Order Print Station**, que acabou de entrar no diretório oficial do WordPress.
{: .lede}

A ideia cabe numa frase: o pedido novo sai na impressora térmica que a loja já tem, direto do navegador. Não tem conta pra criar, não tem versão Pro e o pedido não passa por servidor meu (leia-se, não tem mensalidade).

## Como funciona

No aparelho que fica do lado da impressora, que pode ser celular, _tablet_ ou computador, você abre a página **Print Station** no painel do WordPress. Liga a impressão automática, aperta **Start** e deixa a página aberta. Dali em diante ela procura pedido novo a cada dez segundos.

![Tela da Print Station: o pedido 81 em vermelho, com o aviso NOT PRINTED, acima de quatro pedidos já enviados pra impressora](/assets/img/blog/order-print-station-fila.png)

Repara no pedido de cima, em vermelho. Imprimir quando tudo dá certo é a parte fácil. O que me tomou tempo foi o resto: a bateria da impressora que acaba, a internet que cai, a página que alguém fechou sem querer.

- **O pedido espera numa fila**, guardada no próprio site. Voltou a impressora, ele sai.
- **São três tentativas.** Se não deu, a linha fica vermelha, com som, até alguém resolver.
- **Comanda que pode ter saído duas vezes vem marcada** com "POSSIBLE DUPLICATE" no papel, pra cozinha não fazer a mesma pizza de novo.
- **Página fechada com pedido esperando gera um e-mail** de aviso pra loja.

E tem uma escolha que parece implicância, mas não é: a tela diz "Sent to printer" (enviado pra impressora) e nunca "impresso". O navegador sabe que os dados saíram dele. Se tinha papel na bobina, só quem está do lado da impressora sabe.

## O que você precisa

Uma impressora de 58 mm ou 80 mm, o site em HTTPS e o **Chrome** ou o **Edge** no aparelho que vai ficar ao lado dela. O caminho depende da impressora:

| Sua impressora | Por onde imprime | Sai sozinha? |
|---|---|---|
| Bluetooth de baixa energia (BLE) | Direto do navegador | Sim |
| USB que aparece como porta serial, ou Bluetooth pareada no Windows | Porta serial, no computador | Sim |
| Bluetooth comum, no Android | Aplicativo **RawBT**, à parte | Um toque por pedido |
| Instalada no aparelho, e também iPhone e iPad | Janela de impressão do sistema | Um toque por pedido |

O detalhe chato está na terceira linha. Muita portátil barata só tem o Bluetooth clássico, e esse o navegador não alcança. Não é defeito da sua impressora nem do _plugin_, é limite do navegador mesmo.

## Agora a parte honesta

Bluetooth, porta serial e RawBT estão marcados como **experimentais**. Eles passam nos testes automáticos, que usam uma impressora simulada, mas eu ainda não confirmei nenhum deles no papel. Tenho uma portátil de 58 mm aqui, e esse é o próximo passo.

Por isso a página tem um botão de teste, o **Test print**. Ele imprime uma comanda de mentira, pergunta o que saiu do outro lado e sugere o que mudar. Faça esse teste antes de confiar nele num sábado à noite.

Outras coisas pra saber antes de instalar:

- A página precisa ficar aberta. Fechou, os pedidos esperam.
- No Bluetooth, o Chrome pede pra escolher a impressora de novo toda vez que a página recarrega.
- A tradução pro português está em revisão na comunidade do WordPress. Por enquanto a tela aparece em inglês.

## Vale pra sua loja?

Se você vende pelo WooCommerce, prepara o pedido na hora e já tem uma térmica encostada no balcão, vale o teste: é grátis, e em poucos minutos você descobre se a sua impressora conversa com ele. Agora se você precisa de várias impressoras, uma via pra cada setor ou impressora ligada na rede, ele não faz isso, e é melhor saber agora do que depois de instalar.

O _plugin_ está no [diretório do WordPress](https://wordpress.org/plugins/order-print-station/) (ou procure por "Order Print Station" na tela de plugins do seu painel), e o código está [aberto no GitHub](https://github.com/flavioricardo/order-print-station). Se testar, me conta no [fórum de suporte](https://wordpress.org/support/plugin/order-print-station/) qual é a impressora e o que saiu no papel. Se não saiu nada, conta também, que essa é a resposta que mais me ajuda.
