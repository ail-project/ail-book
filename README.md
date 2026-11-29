# AIL Book

This repository contains the source for the [AIL Framework](https://github.com/ail-project/ail-framework) user guide.

## Build and preview

Install [Quarto](https://quarto.org/docs/get-started/), then run these commands from the repository root.

```sh
quarto preview --to html
quarto render
```

The render writes searchable HTML, `ail-book.pdf` and `ail-book.epub` to `_book/`. The PDF uses Quarto's bundled Typst engine.

## Prepare the Quick Start exercise

Start an AIL training instance and give the learner a **User** account. From the AIL Framework checkout, run the fixture script with the email address of that account.

```sh
./AILENV/bin/python /path/to/ail-book/quick-start/fixtures/seed-investigation.py learner@example.org
```

The script creates an empty **AIL Book practice investigation** in the learner's organisation. If the record already exists, the script reports its ID. Use a fresh training organisation for a group that needs its own empty investigation.

## Prepare the global search exercise

Enable Meilisearch in the training instance and start AIL with the feeder importer and indexer running. From the AIL Framework checkout, run the fixture script to load the fictional messages for the search and Telegram chapters. [AIL indexer setup](https://github.com/ail-project/ail-framework/blob/v7.2/HOWTO.md#indexer)

```sh
./AILENV/bin/python /path/to/ail-book/search-objects-tags/fixtures/seed-chat.py
```

Wait for **AIL Book Search Training** and **Harbor Notes Training Bulletin** to appear under **Chats → Telegram** and for AIL to index their messages. If you loaded the earlier search sample, rerun the command to add the reply, forwarded copy, and source message. If Telegram is new to the training instance, restart AIL after the import so the search service recognises the Telegram scope. In **Search**, clear the selected scopes, select **Telegram** under **Chats**, and search for `lighthouse` to confirm that both exercise matches are visible.

## Add a chapter

Create `chapter-name/index.qmd` and add it to `book.chapters` in `_quarto.yml`. Save the chapter's screenshots in `chapter-name/figures/` and reference them with relative paths such as `figures/dashboard.png`. Give each screenshot descriptive alternative text.

Record each screenshot in `figures/screenshots.yml`. Group filenames by the application, version, and Git commit used to capture them. Use the exact release tag, such as `v7.2`, and include the commit when available. Use `version: null` if the release could not be verified. When you replace a screenshot, move its filename to the entry for the new capture so each filename appears once.

## Publishing

GitHub Actions builds all three formats and checks internal links, heading anchors, and image references on pull requests. Successful builds on `main` are deployed to GitHub Pages. The repository's **Settings → Pages → Source** must be set to **GitHub Actions**.
