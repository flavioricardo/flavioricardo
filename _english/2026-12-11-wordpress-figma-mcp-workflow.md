---
pt: /blog/2026-12-11-fluxo-wordpress-figma-mcp/
title: "From Figma to WordPress: my workflow with Elementor and MCP, from token to cache"
description: "How I work between Figma and WordPress with Elementor and MCP: where each measurement lives, how to write without corrupting the page, the CSS traps and the order to clear the cache."
category: Development
keywords: WordPress, Elementor, Figma, MCP, Model Context Protocol, WP-CLI, design tokens, CSS, cache, accessibility, web development
last_modified_at: 2026-12-15
note: "This post is for developers. The finished sites and products are on the [home page](/)."
---

Figma said 36 pixels of margin. The browser said 52. Nothing was wrong in the Elementor panel, and the numbers still didn't add up. This post is about how I work between Figma and WordPress, with MCP in the middle, and it's for anyone else who has hunted for 16 pixels that came from nowhere.
{: .lede}

Fair warning, this one is different from the rest of the blog: it's developer talk. If you came looking for a website, and not for how it's made on the inside, the [finished work](/) is a much better read (not a single `wp_slash`, I promise).

Still here? Then let me be honest: the steps are the same as in any project. Read the layout, build, measure, check. What I want to show is where each piece of information lives, and where things usually go wrong.

## The three pieces

**Figma** is the source of the measurements. If the number isn't there, it doesn't exist. **WordPress with Elementor** is where the page really lives, with the theme, the plugins, the cache and everything else the layout doesn't tell you.

And **MCP** (Model Context Protocol) is an open protocol that standardizes how a client queries another system's tools and data. If you come from APIs, the idea isn't scary: there's a server, a list of tools and a client that calls each one. Figma has its own server. WordPress has the **MCP Adapter**, the official package that exposes the site's abilities.

On the Figma side, these are the four tools I use the most:

| Tool | What I read from it |
|---|---|
| `get_metadata` | Position and size of each layer |
| `get_variable_defs` | Color, text and spacing variables |
| `get_design_context` | The node in detail: font, line height, radius, padding |
| `get_screenshot` | The picture of the frame, to compare at the end |

You can see these same numbers in Dev Mode, to be clear. And one warning: `get_design_context` returns reference code, **React** with **Tailwind** by default. That code doesn't go into Elementor. I read the values and leave the rest there.

## Before the first screen, the environment

No section starts before these four items:

- **Nothing in production.** A local clone or staging, with a backup I know how to restore.
- **A dedicated user for MCP**, with its own application password and the lowest permission that works. Editor, not Administrator.
- **Credentials out of Git.** The config file goes into `.gitignore` before the first commit.
- **A write test.** I create a draft page, edit it, read it back and delete it.

That last one looks like overkill, but there's a reason. In WordPress, abilities are private by default, so it's quite common for the server to connect, list everything nicely and only let you read. Better to find that out on a draft than halfway through the home page.

When MCP can only read, **WP-CLI** does the writing. Elementor keeps the page tree as JSON, in a post meta called `_elementor_data`, and you can edit it with `wp eval-file`:

```php
$id   = 42;
$json = get_post_meta( $id, '_elementor_data', true );

// A copy before touching anything, outside the public folder.
$copy = "/backups/page-$id-" . time() . '.json';
if ( ! file_put_contents( $copy, $json ) ) {
	WP_CLI::error( 'No copy, nothing was saved.' );
}

$data = json_decode( $json, true );
if ( ! is_array( $data ) ) {
	WP_CLI::error( 'Invalid JSON, nothing was saved.' );
}

// Change only what you need in $data.

$json = wp_json_encode( $data );
update_post_meta( $id, '_elementor_data', wp_slash( $json ) );
```

Look at two things there. The copy, for obvious reasons. And the `wp_slash` at the end: `update_post_meta` strips the backslashes from what it gets, and JSON without its backslashes is broken JSON. Without it, the page usually opens blank in the editor (and then you'll be glad you have that copy).

## Tokens first, screens later

The temptation is to open Elementor and start dragging. I hold back and make the map first:

| In Figma | In Elementor |
|---|---|
| Color variable | Global color |
| Text style | Global font |
| Width of the content frame | Content width, in the site settings |
| Mobile frame | Breakpoint, with its own values |

Two catches here. The first: when a heading uses the global font, its typography field is empty in the JSON, because the link lives under another key, `__globals__`. Read only the field and you'll think the heading has no style, so you type the value in by hand, and that's it, the global no longer applies there.

The second is the font. If it's installed on your machine, the page looks great even when nothing loads (good old "works on my machine"). I check logged out, in the network tab, that the font file really came through.

## One section at a time

With the map ready, the page comes out in slices, always in the same order:

1. I read the desktop frame and the mobile frame, each as a separate layout.
2. I build the section with the globals, no loose colors or fonts.
3. I clear the cache.
4. I measure at both reference widths.
5. Only then do I move on to the next one.

Item 1 deserves an aside: **mobile is not a squeezed desktop**. In Figma the grid changes, the card changes, sometimes even the background color changes. Treat mobile as "whatever is left" and you end up patching it with `@media` until you no longer know which rule wins.

## So where are the 16 pixels?

Remember the margin from the beginning, 36 in Figma and 52 on the screen? In Elementor's classic container, the boxed mode creates two elements: the outer one, with the `elementor-element` class, and the inner one, `.e-con-inner`. The spacing from the panel lives in the inner one. And there were another 16 on the outer one. The two **add up**.

You can see it in the console:

```js
const outer = document.querySelector('.elementor-element-abc1234');
const inner = outer.querySelector(':scope > .e-con-inner');

[outer, inner].map((el) => getComputedStyle(el).paddingLeft);
// ['16px', '36px']
```

It's not the only one. Others I keep written down:

- **Line icons aren't painted with `fill`.** Arrows and checks are usually open paths, drawn with `stroke`. Add a `fill` and the arrow becomes a blob. Check the `:hover` too, that's where it hides.
- **`gap` counts collapsed children.** An accordion item with zero height still takes its turn in the spacing. Zero height is not `display: none`.
- **Commas don't distribute.** In `.a, .b, .c .text`, the `.text` only applies to the last one. The classic symptom is a fix that only works on the third card.
- **`transform` on an animated element.** If Elementor uses `transform` to open the menu, centering with `translate` fights the animation. Center it with margins.

I turned this list into an open source skill for Claude, [elementor-from-figma](https://github.com/flavioricardo/elementor-from-figma): it builds the page, measures it against the design and writes down what didn't match.

## The cache, always the cache

"It still looks the same here." If you've heard that sentence with the fix open right in front of you, you know what I'm talking about. Before going back to the CSS, it's worth finding out **which page that person is getting**. Elementor keeps the compiled CSS, the cache plugin keeps the whole HTML, and sometimes there's a CDN on top of both.

The order is from the inside out:

```bash
wp elementor flush-css

# Now purge the page cache plugin, and the CDN if there is one.

# Two visits to the clean URL, reading the headers.
curl -s -o /dev/null -D - https://staging.example.com/contact/
curl -s -o /dev/null -D - https://staging.example.com/contact/
```

The catch is that "clean URL". Plenty of people test with `?v=2` at the end, but many plugins skip the cache when they see a parameter. You get the new version, everyone else keeps getting the old one.

## Measure first, look later

To call a section done, I start with the numbers. `getBoundingClientRect` gives me the position and size of each block, and I compare them with what came from Figma. Then comes the picture, the page capture next to the frame capture, on desktop and mobile.

Two checks you can't skip:

- **The other width and a sibling page.** A mobile fix breaks the desktop with impressive ease, and shared CSS breaks the page you never touched.
- **The keyboard.** If the component is yours (accordion, dialog, flipping card), it has to open with Enter. If it's a dialog, it also has to close with Esc and give the focus back to where it was. Doing that along with the component is a lot easier than coming back later.

And when a change shouldn't affect the look, like an accessibility fix, I compare the before and after captures pixel by pixel. If something changed, something is wrong.

<div class="checklist">
  <h3>Before going live</h3>
  <ul>
    <li>Is there a backup of the target, and do I know how to restore it?</li>
    <li>Was the MCP user removed or demoted?</li>
    <li>Did the mu-plugins come along? (They're not part of the theme.)</li>
    <li>Any URL from the local environment left in HTML widgets or custom CSS?</li>
    <li>Were the uploads I edited copied over?</li>
    <li>Cache cleared and page checked logged out?</li>
  </ul>
</div>

## Is it for everyone?

If the project already has an organized Figma file, with variables and a mobile frame, this workflow fits well. But if the layout is a picture pasted into a single frame, don't bother with servers and configuration: the measurement you need isn't there, and the conversation is with whoever designed it.

And if `.e-con-inner` was news to you until ten paragraphs ago, my advice is to start there. No protocol explains why 16 plus 36 makes 52. The browser's **Computed** tab does, right?
