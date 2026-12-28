"""Gera ../index.html autossuficiente a partir de index.src.html (fontes e imagens em base64)."""
import base64, pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent
out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root.parent
tipos = {".woff2": "font/woff2", ".webp": "image/webp"}
def uri(m):
    p = root / "assets" / m.group(1)
    return f"data:{tipos[p.suffix]};base64," + base64.b64encode(p.read_bytes()).decode()
html = (root / "index.src.html").read_text(encoding="utf-8")
assert "—" not in html, "travessão no texto"
html = re.sub(r"\{\{([\w.-]+)\}\}", uri, html)
(out / "index.html").write_text(html, encoding="utf-8")
print("ok", len(html) // 1024, "KB")
