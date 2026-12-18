---
layout: post
title: 'Como resolver o "HTTP Basic: Access denied" do GitLab no Windows'
description: "Errou a senha no clone e o Git nunca mais pediu de novo? O Windows guardou a credencial errada. Como apagar pela tela ou pelo terminal e por que hoje o GitLab pede token, não senha."
category: Desenvolvimento
keywords: GitLab, Git, Windows, HTTP Basic Access denied, Authentication failed, Gerenciador de Credenciais, Git Credential Manager, token de acesso pessoal, cmdkey
note: "Versão revisada e atualizada de um texto que publiquei no [Medium](https://medium.com/@flavioricardo/solu%C3%A7%C3%A3o-http-basic-access-denied-do-gitlab-no-windows-4b00678cb148) em 26/11/2018."
---

Você erra a senha do GitLab uma vez, no primeiro clone, e a partir daí o Git nem pergunta mais: só devolve "HTTP Basic: Access denied". O problema não está no GitLab, está no Windows, que guardou a senha errada e continua mandando ela. Esse texto mostra onde ela fica, como apagar e o que mudou de 2018 pra cá.
{: .lede}

Escrevi a primeira versão disso em 2018, quando voltei a trabalhar no Windows (a gente faz o melhor com o que tem). O projeto estava no **GitLab**, e no primeiro `git clone` via HTTPS abriu uma janelinha pedindo usuário e senha. Eu, descuidado, errei a senha. E daí em diante, toda tentativa de clone devolvia a mesma coisa, sem nunca mais pedir senha nenhuma.

Na época a solução não era fácil de achar. Hoje é um pouco mais, mas o erro mudou de cara e ganhou uma segunda causa, então vale atualizar.

## O que o erro quer dizer

Em 2018 a mensagem era seca:

```plaintext
remote: HTTP Basic: Access denied
fatal: Authentication failed
```

Hoje o GitLab explica um pouco mais:

```plaintext
remote: HTTP Basic: Access denied. If a password was provided for Git authentication,
the password was incorrect or you're required to use a token instead of a password.
If a token was provided, it was either incorrect, expired, or improperly scoped.
```

Ou seja, são duas causas possíveis. A primeira é a minha de 2018: **a credencial guardada está errada**. A segunda é nova: **você mandou a senha da conta onde o GitLab exige um token**. Dá pra ter as duas ao mesmo tempo, então vamos pela ordem.

## Onde o Windows guarda a senha errada

Quem guarda é o **Git Credential Manager**, que vem junto com o Git para Windows. Ele salva a credencial no **Gerenciador de Credenciais** do próprio Windows, com o nome `git:https://gitlab.com` (ou o endereço do seu GitLab, se a empresa tiver um próprio). Enquanto ela estiver lá, o Git usa ela sem perguntar nada.

Pela tela, o caminho é o mesmo de 2018:

1. Abra o menu Iniciar e procure por **Gerenciador de Credenciais**.
2. Clique em **Credenciais do Windows**.
3. Em **Credenciais Genéricas**, ache a linha `git:https://gitlab.com`.
4. Abra e clique em **Remover**.

Pelo terminal é mais rápido, e funciona tanto no PowerShell quanto no Prompt de Comando:

```powershell
cmdkey /delete:git:https://gitlab.com
```

Se ele responder que o elemento não foi encontrado, use o nome completo que aparece no `cmdkey /list`:

```powershell
cmdkey /delete:LegacyGeneric:target=git:https://gitlab.com
```

Se você prefere o Git Bash, o próprio Git sabe esquecer uma credencial:

```bash
printf 'protocol=https\nhost=gitlab.com\n\n' | git credential reject
```

Os dois apagam só a credencial daquele endereço, o resto continua lá. Se o seu GitLab não é o `gitlab.com`, troque pelo endereço certo (o `cmdkey /list` mostra o nome exato de cada uma).

## Senha não é mais o que o GitLab quer

Aqui está o que mudou. Se a sua conta tem **autenticação em dois fatores** (e deveria ter), o GitLab não aceita a senha da conta no Git via HTTPS. Pode digitar certinho que o erro volta igual. Ele quer um **token de acesso pessoal** no lugar da senha.

Você tem dois jeitos de resolver isso.

**Deixar o navegador cuidar.** Com a credencial antiga apagada, rode o clone de novo. O Git Credential Manager pergunta como você quer entrar, e a primeira opção, "Web browser", abre o login do GitLab no navegador. Você entra como sempre entra, inclusive com o segundo fator, e ele guarda o acesso sozinho. Se essa pergunta não aparecer, o seu Git é antigo: atualize o Git para Windows, que já traz o Git Credential Manager novo junto. Pro `gitlab.com` funciona sem configurar nada. Num GitLab próprio da empresa, precisa de uma configuração a mais (a [documentação do Git Credential Manager](https://github.com/git-ecosystem/git-credential-manager/blob/main/docs/gitlab.md) mostra o passo a passo).

**Criar um token.** Nas configurações do seu perfil no GitLab, procure por **Personal access tokens** (a [documentação do GitLab](https://docs.gitlab.com/user/profile/personal_access_tokens/) mostra o caminho na versão atual). Crie um token clássico com o escopo `read_repository` (ou `write_repository`, se você vai dar _push_) e cole o token onde o Git pedir a senha. Se você criar um token do tipo _fine-grained_, que não tem escopo, dê a ele permissão de leitura (ou escrita) no repositório. Trate ele como senha mesmo: não manda por chat, não deixa em arquivo do projeto e põe data de validade.

## E se ainda assim não for

Se apagou, entrou de novo e continua dando erro, sobra quase sempre um de dois casos. Ou o token não tem o escopo certo (o próprio erro avisa: "improperly scoped"), ou a URL do remoto tem um usuário embutido, tipo `https://usuario@gitlab.com/...`, e a credencial salva ficou com esse nome junto (`git:https://usuario@gitlab.com`). O `git remote -v` mostra a URL, e o `cmdkey /list` mostra qual credencial está sobrando.

Em 2018 o problema era só uma senha errada guardada num canto do Windows. Hoje continua sendo isso na maioria das vezes, só que com uma pegadinha a mais: às vezes a senha está certa e o GitLab simplesmente não quer senha. Apaga a credencial, entra pelo navegador, e pronto, é só rodar o clone de novo!
