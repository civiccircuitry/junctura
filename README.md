# junctura.org

The website of Junctura Media, a Pennsylvania business in Wilkes-Barre.

The pages are written in `site/build.py`, styled by `site/style.css`, and built into `docs/`, which GitHub Pages publishes:

```
python3 site/build.py
```

The build stops without writing anything if a page has a character outside ASCII, a dash in its text, or a support link that is not a Stripe payment link.

Fonts: Literata and Public Sans, both under the SIL Open Font License (see `site/fonts`).
