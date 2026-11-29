# AIL Book

This repository contains the source for the [AIL Framework](https://github.com/ail-project/ail-framework) user guide.

## Build and preview

Install [Quarto](https://quarto.org/docs/get-started/), then run these commands from the repository root.

```sh
quarto preview --to html
quarto render
```

The render writes searchable HTML, `ail-book.pdf` and `ail-book.epub` to `_book/`. The PDF uses Quarto's bundled Typst engine.

## Add a chapter

Create `chapter-name/index.qmd` and add it to `book.chapters` in `_quarto.yml`. Save the chapter's screenshots in `chapter-name/figures/` and reference them with relative paths such as `figures/dashboard.png`. Give each screenshot descriptive alternative text.

## Publishing

GitHub Actions builds all three formats and checks internal links, heading anchors, and image references on pull requests. Successful builds on `main` are deployed to GitHub Pages. The repository's **Settings → Pages → Source** must be set to **GitHub Actions**.
