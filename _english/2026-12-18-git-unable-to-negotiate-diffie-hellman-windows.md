---
pt: /blog/2026-12-18-git-unable-to-negotiate-diffie-hellman-windows/
title: 'How to fix Git''s "Unable to negotiate" (diffie-hellman-group1-sha1) on Windows'
description: "SSH clone fails saying there's no matching key exchange method? The server is old. How to allow the legacy algorithm for that one server only, without weakening every other connection."
category: Development
keywords: Git, SSH, Windows, Unable to negotiate, no matching key exchange method found, diffie-hellman-group1-sha1, diffie-hellman-group14-sha1, KexAlgorithms, ssh config, OpenSSH
note: "This is a revised and updated version of a post I published on [Medium](https://medium.com/@flavioricardo/solu%C3%A7%C3%A3o-unable-to-negotiate-diffie-hellman-group-do-git-no-windows-327a5bf989e7) (in Portuguese) on Sep 13, 2020."
---

You try to clone a repository over SSH and Git answers "Unable to negotiate", followed by a long name with "diffie-hellman" in the middle. It isn't your key or your permissions: the server is old and only speaks a language your SSH retired. This post shows how to allow that language for that server alone, and why it's not worth allowing it everywhere, like I did in 2020.
{: .lede}

Git errors on **Windows** are a recurring thing (every now and then one shows up that you've never seen). In 2020 mine went like this: I needed to clone a repository from a company Git server that was only reachable over the **VPN**, and got this:

```plaintext
Unable to negotiate with git.company.local port 22: no matching key exchange method found. Their offer: diffie-hellman-group1-sha1,diffie-hellman-group14-sha1
fatal: Could not read from remote repository.

Please make sure you have the correct access rights
and the repository exists.
```

The last line is misleading. Even with my SSH key properly registered, Git kept insisting I had no access to the repository. But the conversation never even got to the key.

## What the error means

Before any password or key, your machine and the server agree on how to encrypt the connection. One of the first choices is the key exchange method (KEX). Each side shows its list and they settle on the first one both accept.

"Their offer" is the server's list. In my case, just two methods: `diffie-hellman-group1-sha1` and `diffie-hellman-group14-sha1`. Both are old, and **OpenSSH**, the SSH that ships with Git for Windows (and with Windows itself), dropped both from its default list a long time ago:

- `diffie-hellman-group1-sha1` left in version 7.0, back in 2015. It uses a 1024-bit key that's within theoretical reach of a known attack (Logjam).
- `diffie-hellman-group14-sha1` left in 8.2, in 2020. The key is 2048 bits, but the SHA-1 it relies on is no longer considered safe.

With nothing in common, the connection dies right there. Your SSH still knows how to speak both, it just won't offer them unless you ask. You can check with `ssh -Q kex`, which lists everything it supports.

## What I did in 2020 (and wouldn't do today)

The fix I published was to create the `config` file in the SSH folder with a single line:

```bash
echo "KexAlgorithms +diffie-hellman-group1-sha1,diffie-hellman-group14-sha1" > ~/.ssh/config
```

It worked, but it has two problems. First, the line applies to **every** SSH connection, not just the old server. In practice your SSH still prefers the modern methods, because the `+` puts the legacy ones at the end of the list. But any server that only offers the weak method (or someone in the middle pretending to be it) now gets accepted without you noticing. Second, `>` wipes whatever was already in the file. If you had other settings there, they're gone.

## How to do it today: allow it for that server only

OpenSSH itself recommends the right way on its [legacy options page](https://www.openssh.com/legacy.html): put the algorithm inside a `Host` block, which applies only to that address.

The file lives at `~/.ssh/config`, which on Windows is `C:\Users\YourUser\.ssh\config` (no extension; if you open it in Notepad, make sure it doesn't save it as `config.txt`). Inside it:

```plaintext
Host git.company.local
    KexAlgorithms +diffie-hellman-group14-sha1
```

Notice three things:

1. **The `Host` name is the same one in the remote URL.** If the remote is `git@git.company.local:team/project.git`, the `Host` is `git.company.local`. If the URL uses an IP, the `Host` is the IP. `git remote -v` shows the URL.
2. **One algorithm only, the least bad one.** The server offered both, so allowing `group14-sha1` is enough. `group1-sha1` only goes in if the server offers nothing else.
3. **The `+` is still there.** It appends the algorithm to the end of the default list instead of replacing the whole list. If the server ever gets updated, your SSH switches to the modern method on its own.

In **Git Bash**, you can add the block without wiping the rest of the file (note the `>>`, which appends, instead of the 2020 `>`):

```bash
mkdir -p ~/.ssh
cat >> ~/.ssh/config <<'EOF'

Host git.company.local
    KexAlgorithms +diffie-hellman-group14-sha1
EOF
```

To check it took, `ssh -G` prints the configuration that would be used for each address, without connecting to anything:

```bash
ssh -G git.company.local | grep -i kexalgorithms
ssh -G github.com | grep -i kexalgorithms
```

`diffie-hellman-group14-sha1` should show up at the end of the first line and not at all in the second. Looks right? Try cloning again.

If it's a one-off (one clone and done), you don't even need to touch the file. You can pass the option straight to Git:

```bash
GIT_SSH_COMMAND="ssh -oKexAlgorithms=+diffie-hellman-group14-sha1" git clone git@git.company.local:team/project.git
```

If, with the algorithm allowed, Git complains about something else, like "no matching host key type found", it's the same problem at another step of the conversation (the server's key type), and the [same OpenSSH page](https://www.openssh.com/legacy.html) shows the right option for it.

## The real fix is on the other side

All of this is a patch. A server that only offers SHA-1 `diffie-hellman` methods in 2026 has had an outdated SSH for years, and OpenSSH itself says the best fix is to upgrade the software on the other end. So if the server belongs to your company, let whoever runs it know. Meanwhile, the `Host` block lets you keep working without weakening everything else.

In 2020 I allowed the old algorithm for everyone because it was the fastest way back to work. Today it would take me the same time, just with the `Host` block: two extra lines, and the rest of your connections stay as safe as they were. Now just run the clone again!
