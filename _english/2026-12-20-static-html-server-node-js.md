---
pt: /blog/2026-12-20-servidor-estatico-html-node-js/
title: "How to create a static HTML server with Node.js (or without installing anything in the project)"
description: "Need to open an HTML file through http://localhost instead of file://? One command does it: npx serve or python -m http.server. And if you want the server inside the project, the server.js with connect and serve-static, revised."
category: Development
keywords: static server, local server, HTML, Node.js, npx serve, python http.server, connect, serve-static, localhost, server.js, file://, CORS
note: "This is a revised and updated version of a post I published on [Medium](https://medium.com/@flavioricardo/como-criar-um-servidor-est%C3%A1tico-de-html-com-node-js-4e7a7ee0a1fd) (in Portuguese) on Jul 4, 2019."
---

To see a static page running at `http://localhost` you no longer need to create a project, install dependencies or write code: `npx serve` or `python -m http.server` does it in one line. This post shows both, the catch almost nobody mentions (they open the folder to your network), and the **Node.js** version I wrote in 2019, revised.
{: .lede}

In the art of crafting semantic _HTML_ and ultra-organized _CSS_, which with their powers combined give birth to fantastic pages, I ran into the need for an _HTTP_ server to serve static pages.

I'm not always working with a framework or library like **React**, which brings its own. Sometimes I'm literally building the static page that will later go into **WordPress** or some other, more conventional technology. Hence the need: start a static server in the simplest, fastest way, without touching the code itself.

## Why not just open the file

Double-clicking `index.html` works, until the page grows a little. The address becomes `file:///C:/...`, and there the browser blocks a few things for security: `<script type="module">` and a `fetch` of a neighboring file, for example, fail with a **CORS** error in the console. Paths that start with a slash (`/css/style.css`) break too, because the slash now means the root of the disk, not the root of the site.

With a local server, the page behaves the way it will behave once it's live.

## Today's way: one line

Go to the project folder in the terminal and pick one of the two.

**If you have Node.js:**

```bash
npx serve
```

The first time, `npx` asks whether it can download the package (answer `y`). Then just open `http://localhost:3000` (if port 3000 is taken it picks another one, so check the address shown in the terminal). Nothing is written to your project, no `package.json`, no `node_modules`.

If **PowerShell** complains that "running scripts is disabled on this system", use `npx.cmd serve`. It's the same program, just without going through the script Windows blocks (the same goes for `npm`, which becomes `npm.cmd`).

**If you have Python:**

```bash
python -m http.server
```

This one ships with Python, so there's nothing to download. The address is `http://localhost:8000`. On Mac and Linux the command is usually `python3` instead of `python`.

In both cases, `Ctrl + C` in the terminal stops the server.

Two differences may confuse you. `serve` drops the `.html` from the address: you open `/about.html` and it redirects to `/about`, which may not match the server where the site will live. Python's server doesn't state the page's encoding, so without a `<meta charset="utf-8">` in the HTML, accented characters and emoji may show up garbled (and that line should be there anyway).

## The catch: the folder is open to the network

By default, both accept connections from any device that can reach your computer, not just from your browser. That's great for testing the page on your phone, and not so great on the coffee shop Wi-Fi. And they serve everything in the folder: I tested with a `.env` file (the one where project passwords usually live) and both handed it over without complaint.

To keep it on your computer only, pass the `127.0.0.1` address:

```bash
npx serve -l tcp://127.0.0.1:3000
```

```bash
python -m http.server 8000 --bind 127.0.0.1
```

And if the project has a folder with only the public files, serve that instead of the root:

```bash
npx serve -l tcp://127.0.0.1:3000 public
```

```bash
python -m http.server 8000 --bind 127.0.0.1 --directory public
```

## The "by hand" version, with Node.js

The solution I found in 2019 was **Node.js** plus two dependencies, **connect** and **serve-static**. It still works, and it still makes sense when you want the server inside the project, at the same version for the whole team, or when you need to change how it behaves.

Back then I used **yarn**. Today I go with **npm**, which already comes with Node.js (the current serve-static requires Node 18 or newer):

```bash
npm init -y
npm install --save-dev connect serve-static
```

Put the site's files in a `public` folder and, outside of it, create a file called `server.js`:

```js
const path = require("node:path");
const connect = require("connect");
const serveStatic = require("serve-static");

const folder = path.join(__dirname, "public");

connect()
  .use(serveStatic(folder))
  .listen(8080, "127.0.0.1", () => {
    console.log("Gorgeous server running at http://localhost:8080");
  });
```

Done. That's it. Seriously. Run `node server.js` and open `http://localhost:8080`.

Besides `const` instead of `var`, two things changed from the original. The first is the folder: in 2019 I served the whole project root, so `server.js` itself and `node_modules` went along with the page. The second is `"127.0.0.1"`, which keeps the server on your computer only. As a bonus, serve-static ignores files that start with a dot, so a `.env` forgotten in the folder returns a 404.

If Node complains that `require is not defined`, your `package.json` has `"type": "module"`. Rename the file to `server.cjs` and run `node server.cjs` (and use that name in the script below too).

As a plus, you can automate it in `package.json`. `npm init` already created a `scripts` block there, so just put the `server` line inside it:

```json
"scripts": {
  "server": "node server.js"
}
```

Now just run `npm run server`. The result is the same as the previous command.

## Which one to use

For a quick look at a page, `npx serve` or `python -m http.server`, whichever you already have. For a project that sticks around, `server.js`. None of them reloads the page by itself when you save a file (that's a job for a tool like **Vite**), and none is meant for putting the site live: Python's own documentation warns that its server is not recommended for production.

In 2019 I wanted the simplest, fastest way, and it took one file, two dependencies and a script. Today it takes one line. Go to the folder, run the command and get back to what matters, which is the _HTML_!
