---
layout: post
title: "Como importar um arquivo SQL pela linha de comando no Windows com XAMPP (e por que o < falha no PowerShell)"
description: "O phpMyAdmin estoura o tempo com dump grande? Importe pela linha de comando com o mysql.exe do XAMPP. E se o PowerShell reclamar do '<', veja as alternativas que funcionam e como manter os acentos com utf8mb4."
category: Desenvolvimento
keywords: XAMPP, MySQL, MariaDB, Windows, PowerShell, importar SQL, dump, linha de comando, mysql.exe, utf8mb4, phpMyAdmin, operador reservado para uso futuro
note: "Versão revisada e atualizada de um texto que publiquei no [Medium](https://medium.com/@flavioricardo/importar-sql-via-linha-de-comando-no-windows-com-xampp-b6b926dc5a24) em 06/12/2018."
---

Importar um _dump_ grande pelo **phpMyAdmin** costuma terminar em tempo esgotado. Pela linha de comando é uma linha só, mas tem uma pegadinha que não existia quando escrevi isso em 2018: o terminal padrão do Windows hoje é o **PowerShell**, e nele o `<` simplesmente não funciona. Esse texto mostra o comando, a pegadinha e o que fazer pra não perder os acentos no caminho.
{: .lede}

Depois de voltar a trabalhar em ambiente **Windows**, todo dia eu esbarrava em alguma dificuldade pra fazer coisas que seriam simples (ou bem intuitivas) no **Linux**.

Uma delas é importar um banco de dados a partir de um _dump_ (arquivo SQL) pela linha de comando, já que muitas vezes a importação excede o tempo de execução quando feita por uma interface visual como o **phpMyAdmin**.

## O comando de 2018

O processo é simples: basta informar o caminho completo do cliente do banco, que fica na pasta de binários do **XAMPP**:

```plaintext
C:\xampp\mysql\bin\mysql.exe -u usuario -p nome_banco < arquivo.sql
```

Troque `usuario` e `nome_banco` pelos seus e informe o arquivo SQL do _dump_ no final. A senha é pedida pelo console depois que você dá Enter (no XAMPP recém-instalado o usuário é `root` e a senha é vazia, então é só apertar Enter de novo).

Um detalhe que mudou nesse meio tempo: o XAMPP não traz mais o MySQL, e sim o **MariaDB** (a versão atual vem com o 10.11). Pra esse uso não muda nada: o programa continua sendo o `mysql.exe`, na mesma pasta, com as mesmas opções.

## A pegadinha: o `<` no PowerShell

Em 2018 o terminal de quem abria "um prompt" no Windows era o **Prompt de Comando** (o `cmd`). Hoje o padrão é o PowerShell, e se você colar o comando acima nele, recebe isso:

```plaintext
Operador '<' reservado para uso futuro.
```

(Em inglês, "The '<' operator is reserved for future use".) O PowerShell não tem redirecionamento de entrada com `<`, nem no Windows PowerShell 5.1 nem no PowerShell 7. O comando não está errado, só está no terminal errado.

Tem três saídas, da que eu mais recomendo pra que eu menos recomendo.

### 1. Pedir pro `cmd` rodar o comando

O jeito mais direto é entregar a linha inteira pro Prompt de Comando, que entende o `<`:

```powershell
cmd /c "C:\xampp\mysql\bin\mysql.exe -u root -p --default-character-set=utf8mb4 nome_banco < arquivo.sql"
```

As aspas são importantes: elas fazem o `<` chegar no `cmd` em vez de ser lido (e recusado) pelo PowerShell. A senha continua sendo pedida no console normalmente.

### 2. Usar o `source` do próprio cliente

O `mysql.exe` tem um comando interno, o `source`, que lê o arquivo sozinho. Com a opção `-e` dá pra rodar ele direto, sem redirecionamento nenhum:

```powershell
C:\xampp\mysql\bin\mysql.exe -u root -p --default-character-set=utf8mb4 nome_banco -e "source C:/Users/SeuUsuario/Downloads/arquivo.sql"
```

Use barras normais (`/`) no caminho do arquivo, que o cliente aceita no Windows, e evite pasta com espaço no nome (se tiver, mova o arquivo pra um lugar mais simples, tipo `C:/dumps/`). Essa forma funciona igual no PowerShell, no `cmd` e no Git Bash.

### 3. `Get-Content` com pipe (melhor evitar)

Você vai achar por aí a versão "bem PowerShell":

```powershell
Get-Content arquivo.sql | C:\xampp\mysql\bin\mysql.exe -u root -p nome_banco
```

Funciona com arquivo pequeno e sem acento. Fora disso, dá problema: o PowerShell lê o arquivo linha por linha (lento num _dump_ de centenas de megas) e, no Windows PowerShell 5.1, que é o que vem no Windows, o texto passa pro programa em ASCII. Resultado: "ação" vira "a??o" dentro do banco, sem erro nenhum na tela. Prefira uma das duas anteriores.

E se você usa o **Git Bash** (que vem com o Git para Windows), o comando original de 2018 funciona do jeito que está, porque lá o `<` existe.

## Os acentos: `utf8mb4`

Reparou no `--default-character-set=utf8mb4` nos comandos acima? Ele diz pro cliente em que codificação o arquivo está. Sem ele, o cliente pode usar outro padrão e os acentos chegam trocados no banco (o clássico "Ã§Ã£o" no lugar de "ção").

O `utf8mb4` é o UTF-8 completo. O antigo `utf8` do MySQL só guardava até 3 bytes por caractere e engasgava com emoji e alguns símbolos, por isso hoje o recomendado é sempre o `utf8mb4`. Se o seu _dump_ foi gerado por um MySQL ou MariaDB recente, ele quase certamente já está nessa codificação, então passar a opção só garante que o cliente leia do mesmo jeito.

## Resumindo

Se for pra guardar uma linha, guarde esta (no PowerShell):

```powershell
cmd /c "C:\xampp\mysql\bin\mysql.exe -u root -p --default-character-set=utf8mb4 nome_banco < arquivo.sql"
```

Em 2018 o problema era só achar o caminho do `mysql.exe`. Hoje ele está no mesmo lugar, mas o terminal mudou embaixo dele. Com o `cmd /c` (ou o `source`) e o `utf8mb4`, o _dump_ entra inteiro e com os acentos no lugar. Agora é só esperar a importação terminar!
