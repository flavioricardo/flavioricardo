---
pt: /blog/2026-12-18-gitlab-http-basic-access-denied-windows/
title: 'How to fix GitLab''s "HTTP Basic: Access denied" on Windows'
description: "Typed the wrong password on clone and Git never asked again? Windows saved the bad credential. How to delete it from the UI or the terminal, and why GitLab now wants a token, not a password."
category: Development
keywords: GitLab, Git, Windows, HTTP Basic Access denied, Authentication failed, Credential Manager, Git Credential Manager, personal access token, cmdkey
note: "This is a revised and updated version of a post I published on [Medium](https://medium.com/@flavioricardo/solu%C3%A7%C3%A3o-http-basic-access-denied-do-gitlab-no-windows-4b00678cb148) (in Portuguese) on Nov 26, 2018."
---

You type your GitLab password wrong once, on the first clone, and from then on Git doesn't even ask: it just answers "HTTP Basic: Access denied". The problem isn't GitLab, it's Windows, which saved the wrong password and keeps sending it. This post shows where it lives, how to delete it and what changed since 2018.
{: .lede}

I wrote the first version of this in 2018, when I went back to working on Windows (you do the best with what you have). The project lived on **GitLab**, and on the first `git clone` over HTTPS a little window popped up asking for my username and password. Being careless, I got the password wrong. From then on, every clone attempt returned the same thing, and it never asked for a password again.

Back then the fix wasn't easy to find. It's a bit easier now, but the error changed its wording and picked up a second cause, so it's worth an update.

## What the error means

In 2018 the message was blunt:

```plaintext
remote: HTTP Basic: Access denied
fatal: Authentication failed
```

Today GitLab explains a little more:

```plaintext
remote: HTTP Basic: Access denied. If a password was provided for Git authentication,
the password was incorrect or you're required to use a token instead of a password.
If a token was provided, it was either incorrect, expired, or improperly scoped.
```

So there are two possible causes. The first is my 2018 one: **the saved credential is wrong**. The second is newer: **you sent your account password where GitLab requires a token**. You can have both at once, so let's take them in order.

## Where Windows keeps the wrong password

The one keeping it is **Git Credential Manager**, which ships with Git for Windows. It saves the credential in Windows' own **Credential Manager**, under the name `git:https://gitlab.com` (or your GitLab's address, if your company runs its own). As long as it's there, Git uses it without asking.

From the UI, the path is the same as in 2018:

1. Open the Start menu and search for **Credential Manager**.
2. Click **Windows Credentials**.
3. Under **Generic Credentials**, find the `git:https://gitlab.com` entry.
4. Expand it and click **Remove**.

The terminal is faster, and this works in both PowerShell and Command Prompt:

```powershell
cmdkey /delete:git:https://gitlab.com
```

If it says the element was not found, use the full name shown by `cmdkey /list`:

```powershell
cmdkey /delete:LegacyGeneric:target=git:https://gitlab.com
```

If you prefer Git Bash, Git itself knows how to forget a credential:

```bash
printf 'protocol=https\nhost=gitlab.com\n\n' | git credential reject
```

Both delete only the credential for that address, everything else stays. If your GitLab isn't `gitlab.com`, swap in the right address (`cmdkey /list` shows the exact name of each one).

## A password is no longer what GitLab wants

Here's what changed. If your account has **two-factor authentication** (and it should), GitLab won't accept your account password for Git over HTTPS. You can type it perfectly and the error comes back the same. It wants a **personal access token** instead of the password.

You have two ways to sort this out.

**Let the browser handle it.** With the old credential deleted, run the clone again. Git Credential Manager asks how you want to sign in, and the first option, "Web browser", opens the GitLab login in your browser. You sign in the way you always do, second factor included, and it stores the access on its own. If that question never shows up, your Git is old: update Git for Windows, which ships the newer Git Credential Manager with it. For `gitlab.com` it works with no setup. On a company's own GitLab it needs one extra bit of configuration (the [Git Credential Manager docs](https://github.com/git-ecosystem/git-credential-manager/blob/main/docs/gitlab.md) walk through it).

**Create a token.** In your GitLab profile settings, look for **Personal access tokens** (the [GitLab docs](https://docs.gitlab.com/user/profile/personal_access_tokens/) show the path in the current version). Create a classic token with the `read_repository` scope (or `write_repository`, if you're going to push) and paste the token where Git asks for the password. If you create a fine-grained token instead, which has no scopes, give it read (or write) permission on the repository. Treat it like a password: don't send it over chat, don't leave it in a project file, and give it an expiration date.

## And if it still fails

If you deleted it, signed in again and it still errors, it's almost always one of two things. Either the token doesn't have the right scope (the error itself says so: "improperly scoped"), or the remote URL has a username baked in, like `https://username@gitlab.com/...`, and the saved credential carries that name too (`git:https://username@gitlab.com`). `git remote -v` shows the URL, and `cmdkey /list` shows which credential is left over.

In 2018 the problem was just a wrong password saved in some corner of Windows. Most of the time it still is, only with one more catch: sometimes the password is right and GitLab simply doesn't want a password. Delete the credential, sign in through the browser, and that's it, just run the clone again!
