# David’s Christmas Wishlist

A lightweight static website generated from the shareable wishlist Markdown. It has no backend, database, or runtime dependencies. The personal general wishlist is not included.

## Update the wishlist

Edit data/wishlist.md. Keep categories as ## headings and each item as a - list entry. Add retailer links and descriptions directly in Markdown.

### Add item images

Put each image file in the repository’s images/ folder, then reference it in the item’s Markdown line with descriptive alt text:

~~~md
- Winter motorcycle gloves ![Black winter motorcycle gloves](images/winter-gloves.jpg) — [RIDEIRON MG7501H](https://example.com/gloves)
~~~

Images are optional. Items without an image remain text-only. Keeping image files in the repository avoids relying on retailer image links that may change or block embedding.

When changes are pushed to main, GitHub Actions rebuilds the wishlist data and publishes the updated site automatically. A local server is only needed if you want to preview changes on your own computer.

## Preview locally (optional)

From the project folder, run python3 -m http.server 8000 and open <http://localhost:8000>.

## GitHub Pages

The included workflow publishes the static site on GitHub Pages at no charge. The website is public and served over HTTPS.
