---
layout: post
title: "IA não é cofre: perigos e cuidados no uso de inteligência artificial"
description: "O que não colar no ChatGPT e afins, como usar placeholder no lugar de dado real de cliente e por que a resposta da IA continua sendo responsabilidade sua."
category: Inteligência artificial
keywords: inteligência artificial, segurança de dados, LGPD, ChatGPT, placeholder, pequenos negócios, venda pelo WhatsApp
note: "Esse texto nasceu de um [carrossel no meu Instagram](https://www.instagram.com/p/DgdUIDImmAS/). Lá eu falo de IA sem complicar, pra quem vende, atende e não tem tempo a perder: [@flavioricardo91](https://www.instagram.com/flavioricardo91/)."
---

Você cola o endereço da cliente no ChatGPT pra pedir ajuda com uma resposta e pronto, aquele dado saiu do seu controle. Esse texto é sobre isso, sobre o que não colar, como trocar dado real por um espaço reservado e por que a resposta da IA continua sendo sua.
{: .lede}

Uso inteligência artificial todo dia, sim, todo dia. Sou desenvolvedor de software há mais de dez anos e hoje boa parte do meu trabalho passa por algum assistente: revisar código, rascunhar texto, organizar ideia, entender um erro esquisito às duas da manhã. Não sou do time que acha que a IA vai acabar com o mundo, mas também não sou do time que cola qualquer coisa ali dentro sem pensar.

E é justamente esse segundo time que me preocupa. Converso com muita gente que vende pelo WhatsApp, que tem loja pequena, que atende cliente sozinha, e o uso que eu mais vejo é o mais perigoso: copiar a conversa inteira com o cliente, com nome, telefone e endereço, e colar no chat pedindo "me ajuda a responder isso aqui". Funciona? Funciona. Precisava ir com os dados? Não precisava.

## O que você digita não some

A sensação de conversar com a IA é de conversa privada, quase um caderno pessoal. Não é. O que você digita fica salvo no **histórico da conversa**, numa conta que pode ser acessada por quem tiver seu login, e dependendo do plano e das configurações, **pode ser usado para treinar o modelo**.

Na prática, isso quer dizer que o CPF que você colou hoje fica guardado num servidor que não é seu, sob regras que não são suas. A maioria das ferramentas tem uma opção nas configurações para não usar suas conversas no treinamento, e vale muito a pena ir lá desligar (sério, faz isso depois de ler esse texto). Mas mesmo desligada, o histórico continua existindo. A forma mais garantida de proteger um dado é ele nunca ter entrado na conversa.

E tem um detalhe que pouca gente lembra: aquele dado não é seu, é do seu cliente. A **LGPD** existe justamente pra isso, e "eu só colei no ChatGPT" não é uma boa resposta se alguém perguntar pra onde foi o telefone dele.

## Placeholder, o melhor amigo de quem usa IA

A solução é simples, tão simples que dá até vergonha de não ter pensado antes. **Placeholder** é um espaço reservado: em vez do dado real, você escreve algo genérico que tem o mesmo formato. A IA entende o que você quer, só nunca vê o dado de verdade.

<div class="swap">
  <p><span class="lbl">No lugar do nome do cliente</span><code>Cliente A</code></p>
  <p><span class="lbl">No lugar do telefone</span><code>11 99999-0000</code></p>
  <p><span class="lbl">No lugar do endereço</span><code>Rua Exemplo, 123</code></p>
  <p><span class="lbl">No lugar do preço de custo</span><code>R$ 00,00</code></p>
</div>

Quer uma resposta educada pra cliente que reclamou do atraso? Escreve "a Cliente A comprou um vestido dia 10, a entrega atrasou 3 dias, ela está chateada, me ajuda a responder com educação". Pronto, a resposta vai ser tão boa quanto seria com o nome verdadeiro, depois é só trocar antes de enviar. Eu faço isso no trabalho com código também: troco chave, senha e dado de usuário por um valor de mentira antes de pedir ajuda.

## O que pode e o que não pode

Não estou dizendo pra ter medo de usar IA, longe disso. Tem muita coisa que é uso tranquilo: escrever texto de post, ter ideia de nome pra promoção, revisar a escrita de uma mensagem, organizar uma lista de tarefas, explicar um assunto que você não entendeu.

Agora, tem coisa que não precisa entrar na conversa para você ter uma resposta boa:

- **CPF, RG** e qualquer documento, seu ou de cliente;
- **senha**, código de verificação e chave de acesso, nunca, em hipótese nenhuma;
- **dados bancários**, número de cartão e chave Pix de terceiros;
- **nome junto com telefone** ou endereço de cliente;
- **lista de contatos** inteira, exportada do WhatsApp ou de planilha;
- **preço de custo**, margem e qualquer número que seu concorrente adoraria ver.

Uma regra que eu uso e funciona bem: se você não mandaria aquela informação num grupo de WhatsApp com desconhecidos, não cola na IA.

## A IA erra, e erra com confiança

Esse é o outro lado, e talvez o mais traiçoeiro. A IA **erra e inventa com a mesma confiança com que acerta**. Ela não fala "acho que", não gagueja, não fica vermelha. Responde bonito, bem escrito, e às vezes completamente errado.

Já teve advogado nos Estados Unidos que levou pro tribunal uma petição citando processos que nunca existiram, todos inventados pelo ChatGPT. Ele não conferiu, o juiz conferiu. Na escala de um pequeno negócio o estrago é menor, mas é do mesmo tipo: um prazo de troca que não existe no Código de Defesa do Consumidor, uma regra de imposto desatualizada, uma promessa pro cliente que você não consegue cumprir.

Lembre também que a IA **não sabe o que é atual** (ela aprendeu com dados até uma certa data) e **não conhece o seu negócio**. Ela não sabe que você não entrega no sábado, que aquele produto acabou ou que a cliente é sua amiga há dez anos. Tudo isso é contexto que só você tem.

No fim, a regra é uma só: **a resposta que sai da sua conta é sua, não da ferramenta**. Se a mensagem foi pro cliente com informação errada, quem errou foi você. Lê antes de enviar, sempre.

## E os golpes, que agora também usam IA

Não dava pra falar de perigo sem falar disso. Os golpistas também descobriram a inteligência artificial, e o golpe clássico do "oi, mudei de número" ficou mais convincente: hoje dá pra imitar voz com poucos segundos de áudio e montar vídeo com o rosto de alguém conhecido.

O cuidado aqui é antigo e continua funcionando. Pedido de dinheiro com urgência, por mensagem ou áudio, mesmo vindo de alguém que você conhece? Liga pra pessoa no número que você já tinha salvo antes de fazer qualquer Pix. Se puder, combina com a família uma palavra-chave só de vocês. Parece exagero até o dia em que não é.

## Checklist pra deixar salvo

<div class="checklist">
  <h3>Antes de colar qualquer coisa na IA</h3>
  <ul>
    <li>Troquei nome, telefone e endereço por placeholder?</li>
    <li>Tirei CPF, RG, senha, dado bancário e preço de custo?</li>
    <li>Desliguei o uso das minhas conversas para treinamento nas configurações?</li>
    <li>Li a resposta inteira antes de mandar pro cliente?</li>
    <li>Conferi em fonte oficial o que envolve lei, prazo, imposto ou saúde?</li>
    <li>Pedido de dinheiro urgente? Liguei pra pessoa antes de pagar?</li>
  </ul>
</div>

A inteligência artificial é das ferramentas mais úteis que apareceram nos últimos anos, e eu sou o primeiro a recomendar. Mas ferramenta boa na mão de quem não toma cuidado continua sendo um risco. Usa sem medo, só não usa sem pensar.
