# David’s Christmas Wishlist

A small static website generated from the shareable gift wishlist Markdown, with no runtime dependencies or backend. The personal general wishlist is not included in this project.

## Update the wishlists

Edit `data/wishlist.md`. Keep categories as `##` headings and items as `-` list entries. Markdown links are rendered as retailer links. Add `**Priority:**` or ⭐ to an item to show a priority badge. Prices and images can be included in the Markdown item text when available.

After editing, run:

```sh
python3 scripts/build.py
```

Then refresh the page. The generator uses only Python’s standard library; the website itself is plain HTML, CSS and JavaScript.

## Preview locally

Run `python3 -m http.server 8000` from the project root and open <http://localhost:8000>.

## GitHub Pages

Push this folder to a GitHub repository’s `main` branch. In repository settings, set Pages source to **GitHub Actions**. The included workflow publishes the static files at no charge. Rebuild `wishlist-data.js` after Markdown edits before pushing.
