"""Generate the redirects for the former QIWE Code website."""

import re
from pathlib import Path

ORIGIN = "https://qiwe-code.ru"
ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "dist"


def page(path):
    destination = ORIGIN + (path or "/")
    canonical = f'<link rel="canonical" href="{destination}">' if path else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>QIWE Code has moved</title>
{canonical}
<script>
const destination = new URL("{ORIGIN}");
destination.pathname = window.location.pathname;
destination.search = window.location.search;
destination.hash = window.location.hash;
window.location.replace(destination.href);
</script>
<noscript><meta http-equiv="refresh" content="0;url={destination}"></noscript>
</head>
<body><p>QIWE Code has moved. <a href="{destination}">Continue to QIWE Code</a>.</p></body>
</html>
"""


def main():
    routes = (ROOT / "routes.txt").read_text().splitlines()
    if "/" not in routes or len(routes) != len(set(routes)):
        raise ValueError("List the home page and each route once")
    for path in routes:
        if not re.fullmatch(r"/(?:[a-z0-9][a-z0-9.-]*/)*", path):
            raise ValueError(f"Invalid site route: {path}")
        target = OUTPUT / path.strip("/") / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page(path))
    (OUTPUT / "404.html").write_text(page(None))
    print(f"Generated {len(routes)} redirects and a fallback page")


if __name__ == "__main__":
    main()
