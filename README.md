# shaya-tech-site

Static website for shaya-tech.com, served by GitHub Pages from `main`.

- Edit content and settings in `build.py`, then run `python3 build.py` to regenerate the HTML.
- Styles: `assets/css/site.css`. Script: `assets/js/site.js`. Self-hosted font: Archivo (OFL), in `assets/fonts/`.
- The Italian site is at `/`; the English site is at `/en/`.

Settings in `build.py` → `CONFIG`:
- `web3forms_key`: free contact-form relay. While it is empty, the form opens the visitor's own mail app.
- `cf_analytics_token`: Cloudflare Web Analytics, cookieless. While it is empty, there is no statistics script.
- `gsc_verification`: Google Search Console verification meta tag.

The privacy notice updates automatically to match which of these services are switched on.
