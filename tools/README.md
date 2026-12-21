# tools

Not part of the website. Nothing in here is linked from a page.

## make-week-sheet.py

Draws `/block-scroll-week.pdf`, the one-page week plan offered on the home page.
Every line is drawn twice with a small random wobble, so it looks drawn by hand
while staying real vector art: the PDF is 71 KB and its text can still be
selected and searched.

Run it, then turn the HTML it writes into the PDF with Chrome:

```
python tools/make-week-sheet.py
chrome --headless=new --no-pdf-header-footer \
  --print-to-pdf=block-scroll-week.pdf tools/roadmap.html
```

It fetches Caveat from Google Fonts the first time and keeps it in `tools/fonts`.
Caveat is under the Open Font Licence, so it can be embedded in the PDF and
passed on with it.

To change the wording, edit the `DAYS` list near the top. The random seed is
fixed, so the strokes come out the same every run unless you change it.
