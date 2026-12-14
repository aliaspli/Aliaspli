# aliaspli.com

Personal website of Ali Alaspli (Ali Omar), served by GitHub Pages from the root of this repository.

## Pages

| English | Arabic |
| --- | --- |
| `index.html` | `ar/index.html` |
| `about/index.html` | `ar/about/index.html` |
| `work/index.html` | `ar/work/index.html` |
| `contact/index.html` | `ar/contact/index.html` |
| `privacy/index.html` | `ar/privacy/index.html` |

`404.html` is the error page for both languages.

## Files

- `style.css` holds the design for every page. Layout proportions follow the golden ratio.
- `fonts/` holds the self-hosted fonts (IBM Plex Sans, IBM Plex Sans Arabic, Newsreader, Noto Naskh Arabic; SIL Open Font License).
- Icons are inline SVG from Lucide (ISC licence) and Simple Icons (CC0).
- `robots.txt` allows search engines and AI crawlers. `llms.txt` is a short summary for AI tools. `sitemap.xml` lists all ten pages with their language pairs.
- `og-image.jpg` is the image shown when a link to the site is shared.
- `CNAME` points the repository to aliaspli.com. Do not delete it.

## Editing

The HTML pages, `style.css` and `sitemap.xml` are generated. Do not edit them by hand. Change the source in `tools/` and rebuild from the repository root:

```
python3 tools/build.py .
```

- `tools/build.py` holds the page text for both languages, the structured data (schema.org JSON-LD) and the `WORK` list. Add an article, statement, report or press item to `WORK` once, with its type, date, publisher and link, and it appears on the Work page in English and Arabic. The home page picks its "Recent" items from the same list by id.
- `tools/main.css` and `tools/fontfaces.css` are the stylesheet sources.
- `tools/icons/` holds the SVG icons the build uses.

When you change a fact in the biography, also update `llms.txt`.

## Contact form

The form on the Contact pages posts to Web3Forms, which emails each message to the inbox its access key was created for. Put the key in `FORM_KEY` in `tools/build.py` and rebuild. The key is public by design. Until it is set, the form tells visitors to use email instead.
