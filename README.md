# shaya-tech-site

Static website for shaya-tech.com, served by GitHub Pages from `main`.

- Edit content and settings in `_tools/build.py`, then run `python3 _tools/build.py` to regenerate the HTML.
- Styles: `assets/css/site.css`. Script: `assets/js/site.js`. Self-hosted font: Archivo (OFL), in `assets/fonts/`.
- The Italian site is at `/`; the English site is at `/en/`.

Settings in `_tools/build.py` → `CONFIG`:
- `formspree_id`: free contact-form relay (Formspree; AJAX works on all plans; free plan is 50 submissions a month). While it is empty, the form opens the visitor's own mail app.
- `show_phone`: shows or hides the public phone number.
- `cf_analytics_token`: Cloudflare Web Analytics, cookieless. While it is empty, there is no statistics script.
- `gsc_verification`: Google Search Console verification meta tag.

The privacy notice updates automatically to match which of these services are switched on.
