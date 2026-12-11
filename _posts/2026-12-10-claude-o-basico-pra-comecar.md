---
layout: post
title: "Claude sem complicação: o básico pra sair da conversa com o trabalho pronto"
description: "O que é o Claude, o que dá pra fazer de graça e como usar arquivos, artefatos, projetos e skills no dia a dia, explicado pra quem vende e atende, sem precisar entender de tecnologia."
category: Inteligência artificial
keywords: Claude, Anthropic, inteligência artificial, como usar o Claude, artefatos, projetos, skills, planilha com IA, iniciantes, pequenos negócios
note: "Esse texto faz parte de uma série: [ChatGPT sem mistério](/blog/2026-12-03-chatgpt-o-basico-pra-comecar/), sobre o jeito de pedir, [Gemini e Nano Banana](/blog/2026-12-03-gemini-nano-banana-imagens-e-videos/), sobre imagem e vídeo, e [IA não é cofre](/blog/2026-12-02-perigos-e-cuidados-no-uso-de-ia/), sobre o que não mandar pra IA. No Instagram eu falo de IA sem complicar, pra quem vende, atende e não tem tempo a perder: [@flavioricardo91](https://www.instagram.com/flavioricardo91/)."
---

Tem uma hora em que conversar com a IA não basta. Você não quer mais um texto bonito na tela, quer a planilha somada, o cardápio montado, a calculadora de orçamento funcionando. É aí que entra o Claude, e esse texto é o básico pra começar, mesmo que você nunca tenha ouvido falar dele.
{: .lede}

Confesso que aqui eu não sou neutro. Sou programador, o **Claude** é a IA que fica aberta no meu computador o dia inteiro, e até o blog que você está lendo tem a mão dele (com a minha conferindo, calma). Por causa disso, muita gente acha que ele é "coisa de programador". Não é. O que ele faz de melhor serve pra quem nunca escreveu uma linha de código na vida.

Se você já leu o meu texto sobre o [ChatGPT](/blog/2026-12-03-chatgpt-o-basico-pra-comecar/), metade do caminho está andado, porque a receita do pedido é a mesma: conta quem você é, o que você quer e como quer a resposta. Então não vou repetir. Vou direto no que muda.

## Primeiro, quem é esse Claude

O Claude (a pronúncia é mais ou menos "clód") é um assistente de IA feito por uma empresa chamada **Anthropic**. Você escreve, ele responde, igual aos outros. Funciona no navegador, em **claude.ai**, ou no aplicativo **Claude** do celular e do computador. Confere se o nome da empresa na loja é Anthropic antes de instalar, porque cópia é o que não falta.

A conta é gratuita (só precisa ter 18 anos ou mais), e quase tudo que está neste texto dá pra fazer nela. O que muda no plano pago é principalmente a quantidade de uso: o grátis tem um limite que se renova a cada poucas horas e outro por semana. Bateu no limite no meio de uma tarefa? Complicado, né? Só resta esperar (ou aproveitar pra tomar um café).

E já vou avisando o que ele **não** faz: foto. O Claude analisa a imagem que você manda e desenha gráfico, diagrama e página, mas não cria foto nem ilustração como as outras ferramentas. Pra isso, o caminho é o [Gemini com o Nano Banana](/blog/2026-12-03-gemini-nano-banana-imagens-e-videos/).

## Manda o arquivo, não a explicação

O primeiro hábito que vale a pena criar é parar de explicar o que já está escrito em algum lugar. Clica no **+** da caixa de texto, escolhe **Adicionar arquivos ou fotos** e manda: o PDF do contrato, a planilha de vendas, a foto do caderno de pedidos. No computador, dá até pra arrastar o arquivo pra dentro da conversa.

E o melhor, ele também **devolve arquivo**. Planilha com fórmula, documento, apresentação, tudo pronto pra baixar. Olha a diferença que faz:

<figure class="mock">
  <div class="chat-cols">
    <div class="chat">
      <p class="chat-lbl">Sem o arquivo</p>
      <p class="bubble me">Como foram as minhas vendas em novembro?</p>
      <p class="bubble ai">Eu não tenho acesso às suas vendas. Se você me mandar a planilha ou os valores, eu analiso pra você.</p>
    </div>
    <div class="chat good">
      <p class="chat-lbl">Com o arquivo</p>
      <p class="bubble me"><span class="att mono">vendas-novembro.xlsx</span>Essas são as vendas da minha loja de bolos. Quais foram os três mais vendidos? Tem algum produto parado? Monta uma planilha com o total por semana.</p>
      <p class="bubble ai"><span class="att mono">resumo-novembro.xlsx</span>Os três mais vendidos foram cenoura, brigadeiro e limão. O pão de mel está parado desde o dia 8. O total por semana está na planilha.</p>
    </div>
  </div>
  <figcaption>Exemplo ilustrativo. Antes de mandar uma planilha, apaga as colunas com nome, telefone e CPF de cliente.</figcaption>
</figure>

## Artefatos, o resultado do lado da conversa

Nome estranho, ideia simples. **Artefato** é aquilo que o Claude cria e que merece ficar fora do bate-papo: um documento, uma apresentação, um cardápio, uma página, uma pequena ferramenta que funciona de verdade. No computador, ele abre numa janela **ao lado da conversa**. Você pede uma mudança de um lado e vê acontecer do outro.

E aqui está, pra mim, a parte mais divertida: a tal "pequena ferramenta". Você descreve o que precisa, sem saber programar, e ele monta.

<figure class="mock">
  <div class="mock-win" role="img" aria-label="Esquema da tela do Claude com um artefato aberto. À esquerda, a conversa com o pedido de uma calculadora de orçamento (1). À direita, o artefato (2): uma calculadora com tamanho, cobertura, entrega e total de 140 reais, e o botão Compartilhar (3) em cima.">
    <div class="mock-bar"><i></i><i></i><i></i></div>
    <div class="mock-split">
      <div class="split-chat">
        <span class="mock-lbl">Conversa<b class="pin">1</b></span>
        <p class="bubble me"><span class="att mono">tabela-de-precos.jpg</span>Faz uma calculadora de orçamento pros meus bolos. Eu escolho o tamanho, a cobertura e a entrega, e ela mostra o total.</p>
        <p class="bubble ai">Pronto! Usei os preços da foto da sua tabela.</p>
      </div>
      <div class="split-art">
        <div class="art-top"><span class="mock-lbl">Artefato<b class="pin">2</b></span><span class="mock-btn">Compartilhar<b class="pin">3</b></span></div>
        <div class="art-card">
          <b>Orçamento de bolo</b>
          <span class="art-row"><span>15 fatias</span><span>R$&nbsp;110</span></span>
          <span class="art-row"><span>Chocolate</span><span>R$&nbsp;18</span></span>
          <span class="art-row"><span>Com entrega</span><span>R$&nbsp;12</span></span>
          <span class="art-row total"><span>Total</span><span>R$&nbsp;140</span></span>
        </div>
      </div>
    </div>
  </div>
  <figcaption>Esquema simplificado da tela no computador, com preços de mentira.</figcaption>
</figure>

1. **A conversa** continua ali. Quer mudar a cor, trocar um preço, incluir um sabor? É só pedir.
2. **O artefato** é a ferramenta pronta, que dá pra clicar e usar na hora.
3. **Compartilhar** gera um link pra você mandar pra outra pessoa. No celular dá pra criar e editar, mas pra mexer no compartilhamento, usa o computador.

Também dá pra começar de um modelo pronto, de documento, apresentação ou design, e tudo que você criar fica guardado na parte de **Artefatos** (em algumas contas, dentro da **Biblioteca**). Algumas ideias pra testar: cardápio da semana, tabela de preços, proposta comercial, _checklist_ de abertura da loja, um quiz de "qual bolo combina com a sua festa". Só um detalhe: se você quer que a ferramenta **guarde informação** (um cadastro, por exemplo), aí já precisa do plano pago.

## Projetos, pra não explicar tudo de novo

Lembra do estagiário muito inteligente que chegou hoje na sua loja, do texto do ChatGPT? O **projeto** é a mesa dele. É um espaço onde você deixa os arquivos e as regras de um assunto, e toda conversa aberta ali dentro já começa sabendo daquilo.

No menu da esquerda, clica em **Projetos** e cria um novo (no plano grátis dá pra ter até cinco). Depois, sobe os arquivos que ele sempre precisa, tipo cardápio e tabela de preços, e escreve as **instruções**. Pode ser simples assim:

<figure class="mock">
  <div class="prompt">
    <p class="prompt-lbl mono">Instruções do projeto "Atendimento"</p>
    <p><span class="part">Tenho uma loja de bolos caseiros e atendo pelo WhatsApp.</span><b class="pin">1</b> <span class="part">Me ajuda a responder clientes com mensagens curtas, simpáticas e com no máximo um emoji.</span><b class="pin">2</b> <span class="part">Use só os preços da tabela que está no projeto.</span><b class="pin">3</b> <span class="part">Se a informação não estiver lá, me avisa em vez de inventar.</span><b class="pin">4</b></p>
  </div>
  <figcaption>Você escreve uma vez, e vale pra todas as conversas daquele projeto.</figcaption>
</figure>

1. **Quem você é**, pra ele ter contexto.
2. **O que ele faz ali dentro**, e em que tom.
3. **De onde vem a informação**, que são os arquivos que você subiu.
4. **O que fazer quando não souber**. Essa é a mais importante, porque toda IA tem mania de inventar quando fica sem resposta.

Um aviso pra não "dar ruim": uma conversa do projeto não sabe o que você falou na outra. O que vale pra todas é o que está nos arquivos e nas instruções. Mudou o preço? Troca o arquivo.

## Skills, pra ele fazer do seu jeito

Se o projeto é a mesa do estagiário, a **skill** é o passo a passo que você deixa na gaveta: "orçamento aqui na loja se faz assim". É uma receita de uma tarefa, guardada com nome, que o Claude abre sozinho quando percebe que é hora de usar. Em português, você vai ver no menu como **Habilidades**.

E você já viu uma funcionando sem saber. Lembra da planilha de vendas lá em cima? O Claude já vem com skills prontas pra **Excel**, **Word**, **PowerPoint** e **PDF**, e usa cada uma quando precisa. A graça é que dá pra criar a sua, e o jeito mais fácil é conversando:

<figure class="mock">
  <div class="chat-cols">
    <div class="chat">
      <p class="chat-lbl">Você ensina uma vez</p>
      <p class="bubble me">Quero criar uma skill pra montar os orçamentos da minha loja de bolos. Antes, me faz as perguntas que você precisar.</p>
      <p class="bubble ai">Combinado! Como você calcula o preço? Cobra entrega? Pede sinal pra reservar a data? Me manda também um orçamento que você já fez e gostou.</p>
    </div>
    <div class="chat good">
      <p class="chat-lbl">Ele faz sempre do seu jeito</p>
      <p class="bubble me">Orçamento pra Cliente A: bolo de cenoura, 15 fatias, com entrega.</p>
      <p class="bubble ai"><span class="opt">Usando a skill orçamento</span>Oi! O bolo de cenoura com 15 fatias fica R$&nbsp;110, mais R$&nbsp;12 da entrega. Total de R$&nbsp;122. Pra reservar a data, peço um sinal de 50% (R$&nbsp;61). Posso anotar?</p>
    </div>
  </div>
  <figcaption>Exemplo ilustrativo, com preços de mentira. Na segunda conversa, você não explicou nada e ele já sabia a regra do sinal.</figcaption>
</figure>

1. **Ensina.** Pede pra criar a skill, responde as perguntas e manda um exemplo pronto. Exemplo bom vale mais que dez explicações.
2. **Salva.** O Claude monta a receita e você confere antes de guardar. Depois ela aparece na lista de **Habilidades**, onde dá pra ligar e desligar (o menu muda de conta pra conta: pode estar em **Personalizar**, **Plugins** ou **Explorar**).
3. **Usa.** Abre uma conversa nova e pede o orçamento normalmente. Se ele não lembrar da skill, chama pelo nome: "usa a minha skill de orçamento".
4. **Ajusta.** Saiu torto? Fala o que errou e pede pra atualizar a skill, senão amanhã ele erra igual.

Confundiu projeto com skill? Normal, um parece mesmo com o outro. O jeito fácil de separar: **projeto é o que ele precisa saber, skill é como ele precisa fazer**. O projeto só vale nas conversas abertas ali dentro, a skill funciona em qualquer conversa. E não sai criando skill pra tudo: se você vai fazer uma vez só, pedir resolve. Agora, se você já explicou a mesma coisa três vezes, é skill.

## O fantasminha e outros cuidados

Nos planos pra pessoa física, incluindo o grátis e os pagos, quem decide se as suas conversas ajudam a treinar a IA é você. O botão fica em **Configurações**, **Privacidade**, na opção **Ajude a melhorar nossos modelos de IA**. Vai lá e confere como está o seu.

Quando você abre uma conversa nova, aparece também um **ícone de fantasma** no canto de cima da tela. É o **chat incógnito**: ele não vai pro histórico, não entra na memória e não é usado pra treinamento. Mas não confunde com invisível, porque a conversa ainda fica guardada por 30 dias nos servidores deles. Incógnito não é cofre (sim, eu vou continuar insistindo [nesse assunto](/blog/2026-12-02-perigos-e-cuidados-no-uso-de-ia/)).

E como aqui a gente manda arquivo inteiro, o cuidado dobra:

- **Limpa antes de mandar.** Uma planilha leva cem clientes de uma vez só. Apaga as colunas de dado pessoal.
- **Confere a conta.** Pega duas ou três linhas e soma na calculadora antes de confiar no total.
- **Testa antes de compartilhar.** A calculadora ficou linda, mas o preço está certo? Cliente cobra o que viu na tela.
- **Desconfia do artefato dos outros.** Se um desconhecido te mandou um link, não digita seus dados ali.
- **Skill pronta, só de quem você confia.** Dá pra baixar skill feita por outras pessoas, mas ela pode trazer instrução escondida. Na dúvida, cria a sua.

## Afinal, qual dos três eu uso?

Essa é a pergunta que todo mundo faz, e a resposta honesta é que os três fazem quase tudo. Mas, se é pra escolher por onde começar:

- Se você quer **foto e vídeo**, vai de **Gemini**.
- Se você quer **um ajudante geral** pro dia a dia e nunca usou nenhum, o **ChatGPT** é um ótimo começo.
- Agora, se o seu problema é **papelada**, planilha, contrato, proposta, documento longo, ou se você quer montar uma ferramentinha só sua, é o **Claude**.

E não precisa casar com nenhum. Os três têm plano grátis, então faz o mesmo pedido nos três e fica com o que te atender melhor.

## A receita pra deixar salva

<div class="checklist">
  <h3>Antes de mandar o trabalho pro Claude</h3>
  <ul>
    <li>Anexei o arquivo em vez de explicar tudo?</li>
    <li>Apaguei os dados pessoais de cliente?</li>
    <li>Disse o que eu quero receber: planilha, documento, página?</li>
    <li>Se eu faço isso toda semana, já virou projeto ou skill?</li>
    <li>Conferi os números antes de usar?</li>
    <li>Testei o artefato antes de mandar o link?</li>
  </ul>
</div>

Lembra que eu comecei dizendo que não sou neutro? Pois é, continuo não sendo. Mas a minha sugestão cabe em qualquer uma das três ferramentas: escolhe a tarefa mais chata da sua semana, aquela planilha que você empurra pra sexta-feira, e manda pra ele hoje. Se funcionar, você ganhou a sexta. Se não funcionar, perdeu dez minutos e a planilha continua lá, te esperando como sempre.
