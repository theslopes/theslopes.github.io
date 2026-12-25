import tempfile
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse
from build import build, load
from validate import validate, is_google_verification

class RenderedPage(HTMLParser):
    def __init__(self, filename):
        super().__init__()
        self.images=[]
        self.related_images=[]
        self.article_images=[]
        self.category_nav=[]
        self.header_links=[]
        self.related_links=[]
        self.visual_links=[]
        self.visual_grid=False
        self.category_layout=False
        self.header_logos=0
        self.events=[]
        self.in_header=False
        self.in_article=False
        self.in_related=False
        self.feed(filename.read_text(encoding="utf-8"))
    def handle_starttag(self,tag,attrs):
        a=dict(attrs); classes=a.get("class","").split()
        if tag=="header": self.in_header=True
        if tag=="main" and "category-page" in classes: self.category_layout=True
        if tag=="div" and "game-grid--visual" in classes: self.visual_grid=True
        if tag=="article": self.in_article=True
        if tag=="section" and "related-section" in classes:
            self.in_related=True; self.events.append("related")
        if tag=="footer": self.events.append("footer")
        if tag=="img":
            src=a.get("src",""); self.images.append(src)
            if self.in_header and "brand-logo" in classes: self.header_logos+=1
            if self.in_article: self.article_images.append(src)
            if self.in_related: self.related_images.append(src)
        if tag=="a":
            href=a.get("href","")
            if "game-card--visual" in classes: self.visual_links.append(href)
            if self.in_header:
                self.header_links.append(href)
                if "nav-category" in classes: self.category_nav.append(href)
            if self.in_related and "related-tile" in classes:
                assert a.get("aria-label"), "Image tile lacks accessible name"
                self.related_links.append(href)
    def handle_endtag(self,tag):
        if tag=="header": self.in_header=False
        if tag=="article": self.in_article=False; self.events.append("article-end")
        if tag=="section" and self.in_related: self.in_related=False

site, games = load("site.json"), load("games.json")
# Test both GitHub Pages URL types and all published games.
for url in ("https://example.github.io/","https://example.github.io/Slope/"):
    with tempfile.TemporaryDirectory() as d:
        out=build(Path(d)/"site",url)
        validate(out,url)
        prefix=urlparse(url).path
        published=[g for g in games if g["status"]=="published"]
        def route(g): return "" if g["slug"]==site["homepage"] else "games/"+g["slug"]+"/"
        page_games={route(g)+"index.html":g for g in published}
        thumbnails={prefix+g["thumbnail"] for g in published if g.get("thumbnail")}
        category_routes={prefix+"categories/"+c["slug"]+"/" for c in site["categories"]}
        expected_logo=int((Path(__file__).resolve().parents[1]/"assets/images/slope-logo.webp").is_file())
        for f in out.rglob("*.html"):
            if is_google_verification(f,out): continue
            page=RenderedPage(f)
            assert set(page.category_nav)==category_routes and len(page.category_nav)==3, "Header categories missing"
            assert prefix+"games/" not in page.header_links, "All games link should not appear in header"
            assert page.header_logos==expected_logo, "Header must render at most one uploaded logo"
            relative=f.relative_to(out).as_posix()
            is_category=relative.startswith("categories/") and relative.count("/")>=2
            actual=set(page.images)&thumbnails
            is_all_games=relative=="games/index.html"
            if is_category or is_all_games:
                rows=published if is_all_games else [g for g in published if g["category"]==relative.split("/")[1]]
                expected={prefix+g["thumbnail"] for g in rows if g.get("thumbnail") and (out/g["thumbnail"]).is_file()}
                assert actual==expected, "Missing or incorrect visual listing thumbnails"
                if rows:
                    assert page.category_layout and page.visual_grid, "Listing must use the shared category-page visual grid"
                    assert page.visual_links==[prefix+route(g) for g in rows], "Visual listing should show each game exactly once in catalog order"
            elif relative in page_games:
                current=page_games[relative]
                assert not (set(page.article_images)&thumbnails), "Featured images should not appear inside the article"
                assert page.events==["article-end","related","footer"], "Related Games must follow article and precede footer"
                assert actual==set(page.related_images)&thumbnails, "Game artwork should be restricted to related tiles"
                related=sorted((g for g in published if g!=current),key=lambda g:g["category"]!=current["category"])[:24]
                assert set(page.related_links)=={prefix+route(g) for g in related}, "Related links incorrect"
                expected={prefix+g["thumbnail"] for g in related if g.get("thumbnail") and (out/g["thumbnail"]).is_file()}
                assert actual==expected, "Related artwork incorrect"
            else:
                assert not actual, "Game artwork should not appear outside visual game listings and Related Games"
        for path in ("about/","privacy/","dmca/"):
            assert (out/path/"index.html").is_file(), "Policy route missing"
            assert (url+path) in (out/"sitemap.xml").read_text(), "Policy missing from sitemap"
        source_verification=Path(__file__).resolve().parents[1]/"verification"
        for src in source_verification.glob("google*.html"):
            dst=out/src.name
            assert dst.is_file() and dst.read_bytes()==src.read_bytes(), "Verification file not copied exactly"
            assert src.name not in (out/"sitemap.xml").read_text(), "Verification file must not be indexed in sitemap"
        token=site.get("google_site_verification","")
        if token:
            assert f'<meta name="google-site-verification" content="{token}">' in (out/"index.html").read_text()
        for g in games:
            if g["slug"] == site["homepage"]:
                assert (out/"index.html").exists()
                continue
            target=out/"games"/g["slug"]/"index.html"
            assert target.exists() == (g["status"]=="published"), "Draft exclusion / published page failed: "+g["slug"]
        for c in site["categories"]:
            assert (out/"categories"/c["slug"]/"index.html").exists()
print("PASS: both GitHub Pages URL types, category links, single header logo, All Games and category card artwork, related tiles after content, article images excluded, policy links, sitemap and verification support.")
