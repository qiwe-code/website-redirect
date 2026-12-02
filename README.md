# QIWE Code website redirects

GitHub Pages serves this site at [iwe-code.ru](https://iwe-code.ru/).
It forwards visitors to [qiwe-code.ru](https://qiwe-code.ru/).

The route list contains the pages published on the former site at migration.
Each page includes its new canonical URL and a link for visitors.
JavaScript preserves the requested path, query, and fragment.
Browsers with JavaScript disabled use an immediate HTML refresh for listed pages.
The fallback page handles other paths in browsers with JavaScript enabled.

Run `python3 build.py` to generate the static pages in `dist/`.
GitHub Actions runs the same command and deploys that directory.
Set the Pages custom domain to `iwe-code.ru` and enforce HTTPS.
