# blockscroll.app

The home page for **Block Scroll**, an Android app that closes Reels, Shorts, TikTok and
Snapchat Spotlight when they open and leaves the rest of each app working.

- App: [Block Scroll on Google Play](https://play.google.com/store/apps/details?id=com.arktechplugins.blockscroll)
- Maker: [ArkTech Plugins](https://www.arktechplugins.com), run by Bhuvneshwari Tech Innovations
- Live site: <https://blockscroll.app/>

## How it is published

GitHub Pages serves the `main` branch from the root folder. There is no build step and nothing
to install: **a push to `main` goes live.** `CNAME` holds the custom domain and must stay in the
repository, and "Enforce HTTPS" must stay on in the Pages settings.

To see the site before pushing, open `index.html` in a browser, or serve the folder so that the
paths beginning with `/` resolve:

```
python -m http.server 8000
```

## What is in here

| File | What it is |
| --- | --- |
| `index.html` | The whole page: text, styles and the script, in a single file |
| `404.html` | Shown for an address that doesn't exist |
| `robots.txt` | Lets every crawler in and points at the sitemap |
| `sitemap.xml` | The one address, `https://blockscroll.app/` (no `www`) |
| `CNAME` | The custom domain. Deleting it takes the site off blockscroll.app |
| `icon.png`, `apple-touch-icon.png` | The app icon, for tabs and home screens |
| `share.jpg` | The 1200×630 picture used when the link is shared |
| `img/*.webp` | Real screens from the app, at two or three sizes each, and the small icons cut from it |
| `img/play-qr.svg` | The code a laptop shows so a phone can open Google Play |
| `fonts/inter-latin.woff2` | Inter, served from this site rather than from Google |

## Rules this page keeps

These were decided for the relaunch in December 2026. They are easy to undo by accident, so they
are written down.

- **No rating anywhere**, in the text or in the structured data. Block Scroll's rating differs
  from country to country, and an invented one can be penalised. The old page claimed 4.8 from
  1,250 ratings, which was not real.
- **Android only.** No "iOS" in the structured data and no claim of an iPhone version.
- **One canonical address**, `https://blockscroll.app/`, with no `www` and no pointing at
  arktechplugins.com. The two sites link to each other; neither replaces the other.
- **Gentle wording.** "A little less", not "quit" or "defeat". Nothing is called powerful, and
  the Accessibility setting is explained plainly and never described as reading the screen.
- **Real pictures only** — screens from the app itself, never illustrations. The black cards are
  small pieces of the app rebuilt in HTML so their switches work; they keep the app's own wording
  and colours (`#ff0100` on black). Copy only screens that exist, and never make up a number: the
  minutes in the Habit Tracker card are from a recording of the app.
- **The first screen is one screen.** Headline, one line, the Google Play button, the phone and
  "Take five minutes" all fit without scrolling, from 360×640 up. Check that after changing any
  of them.
- **Real reviews only**, word for word, with the names people posted publicly and no email
  addresses.
- **No line through a feature.** The feeds are listed with a tick. They used to be crossed out in
  red to show them closing, and it read as "not included".
- **Movement follows the reader.** The phone at the top floats; everything below it arrives once,
  as it is reached, and the switches turn on one after another. Each part always finishes and then
  stays put, so nobody sees it half done. The script marks what will move, so without the script,
  or for anyone who has asked their system to reduce motion, the whole page is simply there.
- **No keywords meta tag.** Search engines ignore it.

## Links that must keep working

Other places point at these, so change them only on purpose:

- Privacy policy: <https://www.arktechplugins.com/blockscroll-privacy-policy>
- Setting it up: <https://www.arktechplugins.com/set-up-block-scroll>
- When it stops: <https://www.arktechplugins.com/block-scroll-not-working>

`app-ads.txt` lives at <https://www.arktechplugins.com/app-ads.txt>, because that is the
developer website listed in the Play Console. If that listing is ever changed to blockscroll.app,
the same file has to be put at `https://blockscroll.app/app-ads.txt` first, or AdMob earnings
stop.

## After a change goes live

Check https, `www`, an address that doesn't exist, `/robots.txt` and `/sitemap.xml`, then run
Google's Rich Results Test on the home page and confirm it still shows no rating and Android
only.

## The week plan

`/block-scroll-week.pdf` is the one-page plan offered on the home page. It is drawn by
`tools/make-week-sheet.py`, which also writes the preview images in `img/week-sheet*.webp`.
See `tools/README.md` to change its wording. The page states the file size, so check it still
matches after a rebuild.
