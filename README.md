# ashkan.us

My personal site: plain static pages, no framework.

- `docs/` is the finished site. GitHub Pages serves this folder.
- `content.py` holds all the text.
- `style.css`, `site.js` and `build.py` are the design and the build script.

To change something, edit the text or design, then run `python3 build.py`. Nothing needs installing.

The contact form stays off until a form service address is set as `FORM_ENDPOINT` in `build.py`.
