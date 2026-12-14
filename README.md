# aliaspli.com

Personal website of Ali Alaspli (Ali Omar), served by GitHub Pages from the root of this repository.

## Pages

| English | Arabic |
| --- | --- |
| `index.html` | `ar/index.html` |
| `about/index.html` | `ar/about/index.html` |
| `contact/index.html` | `ar/contact/index.html` |
| `privacy/index.html` | `ar/privacy/index.html` |

`404.html` is the error page for both languages.

## Files

- `style.css` holds the design for every page. Layout proportions follow the golden ratio.
- `fonts/` holds the self-hosted fonts (IBM Plex Sans, IBM Plex Sans Arabic, Newsreader, Noto Naskh Arabic; SIL Open Font License).
- Icons are inline SVG from Lucide (ISC licence) and Simple Icons (CC0).
- `robots.txt` allows search engines and AI crawlers. `llms.txt` is a short summary for AI tools. `sitemap.xml` lists all eight pages with their language pairs.
- `og-image.jpg` is the image shown when a link to the site is shared.
- `CNAME` points the repository to aliaspli.com. Do not delete it.

## Editing

Each page carries its structured data (schema.org JSON-LD) in its `<head>`. When you change a fact in the biography, change it in both languages, in the structured data and in `llms.txt`.
