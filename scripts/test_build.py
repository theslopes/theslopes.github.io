import tempfile
from pathlib import Path
from build import build, load
from validate import validate

site, games = load("site.json"), load("games.json")
# Test organization-root and personal-repository subdirectory deployment.
for url in ("https://example.github.io/","https://example.github.io/Slope/"):
    with tempfile.TemporaryDirectory() as d:
        out=build(Path(d)/"site",url)
        validate(out,url)
        for g in games:
            if g["slug"] == site["homepage"]:
                assert (out/"index.html").exists()
                continue
            target=out/"games"/g["slug"]/"index.html"
            assert target.exists() == (g["status"]=="published"), "Draft exclusion / published page failed: "+g["slug"]
        for c in site["categories"]:
            assert (out/"categories"/c["slug"]/"index.html").exists()
print("PASS: both GitHub Pages URL types, category routes and draft exclusion.")
