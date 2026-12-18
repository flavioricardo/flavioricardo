---
layout: post
title: 'Como resolver o "Unable to negotiate" (diffie-hellman-group1-sha1) do Git no Windows'
description: "O clone via SSH falha dizendo que não achou método de troca de chaves em comum? O servidor é antigo. Como liberar o algoritmo legado só pra esse servidor, sem enfraquecer todas as suas conexões."
category: Desenvolvimento
keywords: Git, SSH, Windows, Unable to negotiate, no matching key exchange method found, diffie-hellman-group1-sha1, diffie-hellman-group14-sha1, KexAlgorithms, ssh config, OpenSSH
note: "Versão revisada e atualizada de um texto que publiquei no [Medium](https://medium.com/@flavioricardo/solu%C3%A7%C3%A3o-unable-to-negotiate-diffie-hellman-group-do-git-no-windows-327a5bf989e7) em 13/09/2020."
---

Você tenta clonar um repositório via SSH e o Git devolve "Unable to negotiate", seguido de um nome comprido com "diffie-hellman" no meio. Não é a sua chave, nem a sua permissão: o servidor é antigo e só fala uma língua que o seu SSH aposentou. Esse texto mostra como liberar essa língua só pra ele, e por que não vale liberar pra todo mundo, como eu fiz em 2020.
{: .lede}

Erro de **Git** no **Windows** é coisa recorrente (vez ou outra aparece um que você nunca viu). Em 2020 o meu foi assim: precisei clonar um repositório num servidor Git da empresa, que só abria conectado à **VPN**, e recebi isso:

```plaintext
Unable to negotiate with git.empresa.local port 22: no matching key exchange method found. Their offer: diffie-hellman-group1-sha1,diffie-hellman-group14-sha1
fatal: Could not read from remote repository.

Please make sure you have the correct access rights
and the repository exists.
```

A última linha engana. Mesmo com a minha chave SSH cadastrada certinho, o Git insistia que eu não tinha acesso ao repositório. Só que a conversa nem chegou na parte da chave.

## O que o erro quer dizer

Antes de qualquer senha ou chave, o seu computador e o servidor combinam como vão cifrar a conexão. Uma das primeiras escolhas é o método de troca de chaves (_key exchange_, ou KEX). Cada lado mostra a sua lista e eles ficam com o primeiro que os dois aceitam.

O "Their offer" é a lista do servidor. No meu caso, só dois métodos: `diffie-hellman-group1-sha1` e `diffie-hellman-group14-sha1`. Os dois são velhos, e o **OpenSSH**, que é o SSH que vem no Git para Windows (e no próprio Windows), tirou os dois da lista padrão faz tempo:

- `diffie-hellman-group1-sha1` saiu na versão 7.0, de 2015. Usa uma chave de 1024 bits que está ao alcance teórico de um ataque conhecido (o _Logjam_).
- `diffie-hellman-group14-sha1` saiu na 8.2, de 2020. A chave é de 2048 bits, mas o SHA-1 que ele usa já não é considerado seguro.

Sem nada em comum, a conexão morre ali. O seu SSH ainda sabe falar os dois, só não oferece sem você pedir. Dá pra conferir com `ssh -Q kex`, que lista tudo o que ele suporta.

## O que eu fiz em 2020 (e não faria hoje)

A solução que publiquei foi criar o arquivo `config` na pasta do SSH com uma linha só:

```bash
echo "KexAlgorithms +diffie-hellman-group1-sha1,diffie-hellman-group14-sha1" > ~/.ssh/config
```

Funcionou, mas tem dois problemas. Primeiro, a linha vale pra **todas** as conexões SSH, não só pro servidor velho. Na prática o seu SSH continua preferindo os métodos modernos, porque o `+` coloca os legados no fim da lista. Mas qualquer servidor que só ofereça o método fraco (ou alguém no meio do caminho fingindo ser ele) passa a ser aceito sem você perceber. Segundo, o `>` apaga o que já existia no arquivo. Se você tinha outras configurações ali, elas foram embora.

## Como fazer hoje: liberar só pra esse servidor

O próprio OpenSSH recomenda o caminho certo na [página de opções legadas](https://www.openssh.com/legacy.html): pôr o algoritmo dentro de um bloco `Host`, que vale só pra aquele endereço.

O arquivo fica em `~/.ssh/config`, que no Windows é `C:\Users\SeuUsuario\.ssh\config` (sem extensão; se abrir no Bloco de Notas, cuidado pra ele não salvar como `config.txt`). Dentro dele:

```plaintext
Host git.empresa.local
    KexAlgorithms +diffie-hellman-group14-sha1
```

Repare em três coisas:

1. **O nome do `Host` é o mesmo que aparece na URL do remoto.** Se o remoto é `git@git.empresa.local:time/projeto.git`, o `Host` é `git.empresa.local`. Se a URL usa IP, o `Host` é o IP. O `git remote -v` mostra a URL.
2. **Só um algoritmo, e o menos ruim.** O servidor oferecia os dois, então basta liberar o `group14-sha1`. O `group1-sha1` só entra se o servidor oferecer apenas ele.
3. **O `+` continua lá.** Ele acrescenta o algoritmo no fim da lista padrão em vez de trocar a lista inteira. Se um dia o servidor for atualizado, o seu SSH passa a usar o método moderno sozinho.

No **Git Bash**, dá pra acrescentar o bloco sem apagar o resto do arquivo (repara no `>>`, que adiciona no fim, em vez do `>` de 2020):

```bash
mkdir -p ~/.ssh
cat >> ~/.ssh/config <<'EOF'

Host git.empresa.local
    KexAlgorithms +diffie-hellman-group14-sha1
EOF
```

Pra conferir que pegou, o `ssh -G` mostra a configuração que seria usada pra cada endereço, sem conectar em nada:

```bash
ssh -G git.empresa.local | grep -i kexalgorithms
ssh -G github.com | grep -i kexalgorithms
```

O `diffie-hellman-group14-sha1` tem que aparecer no fim da primeira linha e não aparecer na segunda. Pegou? Tente clonar de novo.

Se é uma coisa de uma vez só (um clone e pronto), nem precisa mexer no arquivo. Dá pra passar a opção direto pro Git:

```bash
GIT_SSH_COMMAND="ssh -oKexAlgorithms=+diffie-hellman-group14-sha1" git clone git@git.empresa.local:time/projeto.git
```

Se, com o algoritmo liberado, o Git reclamar de outra coisa, tipo "no matching host key type found", é o mesmo problema em outro passo da conversa (o tipo de chave do servidor) e a [mesma página do OpenSSH](https://www.openssh.com/legacy.html) mostra a opção certa pra ele.

## A solução de verdade é do outro lado

Isso tudo é remendo. Um servidor que só oferece métodos `diffie-hellman` com SHA-1 em 2026 está com o SSH desatualizado há anos, e o próprio OpenSSH diz que o melhor é atualizar o software do outro lado. Então, se o servidor é da sua empresa, vale avisar quem cuida dele. Enquanto isso, o bloco `Host` deixa você trabalhar sem enfraquecer o resto.

Em 2020 eu liberei o algoritmo velho pra todo mundo porque era o jeito mais rápido de voltar a trabalhar. Hoje levaria o mesmo tempo, só que com o bloco `Host`: duas linhas a mais e o resto das suas conexões continua tão seguro quanto antes. Agora é só rodar o clone de novo!
