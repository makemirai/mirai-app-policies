"""各アプリのフォルダの privacy-policy.md から、公開用の HTML（<アプリ>/privacy/index.html）を作る。

使い方：pip install markdown のあと python tools/build.py
"""
import pathlib
import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
APPS = {"mado": {"name": "MADO", "icon": "../../assets/mado-icon.png"}}

PAGE = """<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="../../assets/style.css">
</head>
<body>
<main>
<header class="brand"><img src="{icon}" alt="">{name} ／ MirAI</header>
{body}
<footer>© MirAI</footer>
</main>
</body>
</html>
"""

for folder, app in APPS.items():
    src = ROOT / folder / "privacy-policy.md"
    text = src.read_text(encoding="utf-8")
    title = text.splitlines()[0].lstrip("# ").strip()
    body = markdown.markdown(text, extensions=["tables"])
    out = ROOT / folder / "privacy" / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PAGE.format(title=title, body=body, **app), encoding="utf-8")
    print("wrote", out.relative_to(ROOT))
