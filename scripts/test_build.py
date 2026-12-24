import tempfile
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse
from build import build, load
from validate import validate

class RenderedPage(HTMLParser):
    def __init__(self, filename):
        super().__init__()
        self.images=[]
        self.category_nav=[]
        self.header_logos=0
        self.in_header=False
        self.feed(filename.read_text(encoding="utf-8"))
    def handle_starttag(self,tag,attrs):
        a=dict(attrs); classes=a.get("class","").split()
        if tag=="header": self.in_header=True
        if tag=="img":
            self.images.append(a.get("src",""))
            if self.in_header and "brand-logo" in classes: self.header_logos+=1
        if self.in_header and tag=="a" and "nav-category" in classes:
            self.category_nav.append(a.get("href",""))
    def handle_endtag(self,tag):
        if tag=="header": self.in_header=False

site, games = load("site.json"), load("games.json")
# Test organization-root and personal-repository subdirectory deployment.
for url in ("https://example.github.io/","https://example.github.io/Slope/"):
    with tempfile.TemporaryDirectory() as d:
        out=build(Path(d)/"site",url)
        validate(out,url)
        prefix=urlparse(url).path
        published=[g for g in games if g["status"]=="published"]
        thumbnails={prefix+g["thumbnail"] for g in published if g.get("thumbnail")}
        category_routes={prefix+"categories/"+c["slug"]+"/" for c in site["categories"]}
        expected_logo=int((Path(__file__).resolve().parents[1]/"assets/images/slope-logo.webp").is_file())
        for f in out.rglob("*.html"):
            page=RenderedPage(f)
            assert set(page.category_nav)==category_routes and len(page.category_nav)==3, "Header categories missing"
            assert page.header_logos==expected_logo, "Header must render at most one uploaded logo"
            route=f.relative_to(out).as_posix()
            is_category=route.startswith("categories/") and route.count("/")>=2
            actual=set(page.images)&thumbnails
            if not is_category:
                assert not actual, "Featured images may only appear visually on category pages"
            else:
                slug=route.split("/")[1]
                expected={prefix+g["thumbnail"] for g in published if g["category"]==slug and g.get("thumbnail") and (out/g["thumbnail"]).is_file()}
                assert actual==expected, "Missing or incorrect category thumbnails"
        for g in games:
            if g["slug"] == site["homepage"]:
                assert (out/"index.html").exists()
                continue
            target=out/"games"/g["slug"]/"index.html"
            assert target.exists() == (g["status"]=="published"), "Draft exclusion / published page failed: "+g["slug"]
        for c in site["categories"]:
            assert (out/"categories"/c["slug"]/"index.html").exists()
print("PASS: both GitHub Pages URL types, header category links, category-only thumbnails, single header logo and draft exclusion.")
