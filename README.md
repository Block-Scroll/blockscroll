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
| `index.html` | The whole page: text, styles and the one small script, in a single file |
| `404.html` | Shown for an address that doesn't exist |
| `robots.txt` | Lets every crawler in and points at the sitemap |
| `sitemap.xml` | The one address, `https://blockscroll.app/` (no `www`) |
| `CNAME` | The custom domain. Deleting it takes the site off blockscroll.app |
| `icon.png`, `apple-touch-icon.png` | The app icon, for tabs and home screens |
| `share.jpg` | The 1200×630 picture used when the link is shared |
| `img/*.webp` | Real screens from the app, at two sizes each |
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
- **Real pictures only** — screens from the app itself, never illustrations.
- **Real reviews only**, word for word, with the names people posted publicly and no email
  addresses.
- **Motion follows the scroll bar** and stops entirely for anyone who has asked their system to
  reduce motion.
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
