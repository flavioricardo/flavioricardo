---
pt: /blog/2026-12-31-order-print-station-impressora-termica-woocommerce/
title: "WooCommerce orders straight to your thermal printer, no monthly fee: I built a plugin"
description: "Order Print Station prints new WooCommerce orders on the thermal printer the shop already has, straight from the browser. Free, no account, no cloud service. How it works, what you need and what it doesn't do."
category: Development
keywords: WooCommerce, thermal printer, receipt, order printing, WordPress plugin, Bluetooth, RawBT, 58 mm, 80 mm, kitchen, restaurant, Order Print Station
note: "Order Print Station is free and open source. Other products and work are on the [home page](/)."
---

The order came in, the customer paid, and the kitchen has no idea. Somebody has to see the e-mail, open the dashboard and shout it across the room. To fix that stretch of the road I built a **WooCommerce** plugin, **Order Print Station**, and it has just landed in the official WordPress directory.
{: .lede}

The idea fits in one sentence: new orders come out on the thermal printer the shop already has, straight from the browser. There's no account to create, no Pro version, and orders don't go through any server of mine (which is to say, no monthly fee).

## How it works

On the device that sits next to the printer, be it a phone, a tablet or a computer, you open the **Print Station** page in the WordPress dashboard. Turn on automatic printing, press **Start** and leave the page open. From then on it looks for new orders every ten seconds.

![The Print Station screen: order 81 in red, marked NOT PRINTED, above four orders already sent to the printer](/assets/img/blog/order-print-station-fila.png)

Look at the order on top, the red one. Printing when everything goes right is the easy part. What took me time was the rest: the printer that runs out of battery, the internet that drops, the page somebody closed by accident.

- **Orders wait in a queue** kept on your own site. When the printer comes back, they come out.
- **Each one gets three attempts.** After that the row turns red, with a sound, until somebody deals with it.
- **A ticket that may have come out twice says so**, with "POSSIBLE DUPLICATE" on the paper, so the kitchen doesn't make the same pizza again.
- **A closed page with orders waiting sends the shop an e-mail.**

There's also a choice that looks like nitpicking, but isn't: the screen says "Sent to printer" and never "Printed". The browser knows the data left. Whether there was paper on the roll, only the person standing next to the printer knows.

## What you need

A 58 mm or 80 mm printer, a site with HTTPS, and **Chrome** or **Edge** on the device that stays next to it. The way in depends on the printer:

| Your printer | How it prints | By itself? |
|---|---|---|
| Bluetooth Low Energy (BLE) | Straight from the browser | Yes |
| USB that shows up as a serial port, or Bluetooth paired with Windows | Serial port, on a computer | Yes |
| Regular Bluetooth, on Android | The **RawBT** app, installed separately | One tap per order |
| Installed on the device, plus iPhone and iPad | The system print window | One tap per order |

The annoying detail is in the third row. Many cheap portable printers only have classic Bluetooth, and browsers can't reach it. That's not a fault in your printer or in the plugin, it's a limit of the browser.

## Now the honest part

Bluetooth, serial port and RawBT are labeled **experimental**. They pass the automated tests, which use a simulated printer, but I haven't confirmed any of them on paper yet. I have a 58 mm portable here, and that's the next step.

That's why the page has a **Test print** button. It prints a made-up ticket, asks what came out on the other end and suggests what to change. Run it before you count on the plugin on a Saturday night.

A few more things to know before installing:

- The page has to stay open. Close it and orders wait.
- With Bluetooth, Chrome asks you to pick the printer again every time the page reloads.

## Is it for your shop?

If you sell through WooCommerce, prepare orders on the spot and already have a thermal printer on the counter, it's worth a try: it's free, and in a few minutes you'll find out whether your printer gets along with it. But if you need several printers, one ticket per station or a network printer, it doesn't do that, and it's better to know now than after installing.

The plugin is in the [WordPress directory](https://wordpress.org/plugins/order-print-station/) (or search for "Order Print Station" on your dashboard's plugins screen), and the code is [open on GitHub](https://github.com/flavioricardo/order-print-station). If you try it, tell me in the [support forum](https://wordpress.org/support/plugin/order-print-station/) which printer you have and what came out on paper. If nothing came out, tell me too, because that's the answer that helps me most.
