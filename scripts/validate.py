#!/usr/bin/env python3
"""Check generated HTML, routes, SEO metadata, sitemap, and the homepage iframe."""
import argparse, json, re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote
from xml.etree import ElementTree as ET

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links=[]; self.navigation=[]; self.h1=0; self.title=0; self.desc=0; self.canonical=[]; self.noindex=False; self.order=[]; self.ids=set();self.duplicates=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag in ("h1","iframe","header"): self.order.append(tag)
        if tag=="h1": self.h1+=1
        if tag=="title": self.title+=1
        if tag=="meta" and a.get("name")=="description" and a.get("content"): self.desc+=1
        if tag=="meta" and a.get("name")=="robots" and "noindex" in a.get("content",""): self.noindex=True
        if tag=="link" and a.get("rel")=="canonical": self.canonical.append(a.get("href"))
        if tag in ("a","area") and a.get("href"): self.navigation.append(a["href"])
        if tag=="form" and a.get("action"): self.navigation.append(a["action"])
        if tag=="iframe":
            assert a.get("src","").startswith("https://"),"Game iframe is not HTTPS"
            assert a.get("title") and "allowfullscreen" in a,"Iframe needs title and fullscreen permission"
        if a.get("id"):
            if a["id"] in self.ids: self.duplicates.append(a["id"])
            self.ids.add(a["id"])
        for attr in ("href","src"):
            if a.get(attr): self.links.append(a[attr])

def is_google_verification(file, root):
    return (file.parent==root and bool(re.fullmatch(r"google[A-Za-z0-9_-]+\.html",file.name))
            and file.read_text(encoding="utf-8").strip()=="google-site-verification: "+file.name)

def validate(directory, site_url):
    root=directory.resolve(); url=site_url.rstrip("/")+"/"; prefix=urlparse(url).path
    files=sorted(f for f in root.rglob("*.html") if not is_google_verification(f,root)); errors=[]; indexable=set(); seen=set(); pages={}
    for file in files:
        page=Page(); page.feed(file.read_text(encoding="utf-8"))
        rel=file.relative_to(root).as_posix(); route=rel.removesuffix("index.html") if rel.endswith("index.html") else rel
        expected=url+route
        pages[prefix+route]=page
        if (page.h1,page.title,page.desc)!=(1,1,1): errors.append(rel+": needs one H1, title, description")
        if page.canonical!=[expected]: errors.append(rel+": incorrect canonical")
        if expected in seen: errors.append(rel+": duplicated canonical")
        seen.add(expected)
        if not page.noindex: indexable.add(expected)
        if page.duplicates: errors.append(rel+": duplicate IDs")
        if "iframe" in page.order and not page.order.index("header")<page.order.index("iframe")<page.order.index("h1"): errors.append(rel+": game must follow header and precede H1")
        if rel=="index.html" and "iframe" not in page.order: errors.append("Missing homepage iframe")
        # All clickable destinations and form submissions must remain internal.
        # The HTTPS iframe and JSON-LD vocabulary URL are not visitor navigation.
        for href in page.navigation:
            dest=urlparse(href)
            if dest.scheme or dest.netloc:
                origin=urlparse(url)
                if (dest.scheme,dest.netloc)!=(origin.scheme,origin.netloc) or not dest.path.startswith(prefix):
                    errors.append(rel+": outbound destination "+href)
        for href in page.links:
            p=urlparse(href)
            if p.scheme or p.netloc: continue
            if href.startswith("#"):
                if href[1:] not in page.ids: errors.append(rel+": broken anchor "+href)
                continue
            if not p.path.startswith(prefix): errors.append(rel+": bad base path "+href); continue
            target=root/unquote(p.path.removeprefix(prefix))
            if target.is_dir(): target=target/"index.html"
            if not target.is_file(): errors.append(rel+": broken link "+href)
    xml=ET.parse(root/"sitemap.xml")
    locations=[el.text for el in xml.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
    if len(locations)!=len(set(locations)) or set(locations)!=indexable: errors.append("Sitemap and indexable canonicals differ")
    if "Sitemap: "+url+"sitemap.xml" not in (root/"robots.txt").read_text(): errors.append("Invalid sitemap directive")
    catalog=json.loads((root/"game-catalog.json").read_text())
    if not catalog or any(not (root/(g["path"].removeprefix(prefix))/"index.html").is_file() for g in catalog): errors.append("Invalid game catalog")
    if catalog:
        # Catalog and category hubs provide crawlable links; for batches of
        # twenty-five or fewer games, every game must also link to every other game.
        paths={g["path"] for g in catalog}
        listing=pages.get(prefix+"games/")
        if not listing or not paths.issubset(set(listing.navigation)):
            errors.append("Game directory is missing a published game")
        for path in paths:
            page=pages.get(path)
            if not page: continue
            category_inbound=any(path in p.navigation for route,p in pages.items()
                                 if route.startswith(prefix+"categories/") and route!=prefix+"categories/")
            if not category_inbound: errors.append(path+": no category link to game")
            if len(paths)<=25 and not (paths-{path}).issubset(set(page.navigation)):
                errors.append(path+": missing direct links to other published games")
            if not any(path in p.navigation for route,p in pages.items() if route!=path):
                errors.append(path+": orphan game")
    # Site-information routes must be reachable from every normal content page.
    policy_paths={prefix+"about/",prefix+"privacy/",prefix+"dmca/"}
    for route,page in pages.items():
        if not policy_paths.issubset(set(page.navigation)):
            errors.append(route+": missing site policy link")
    if not policy_paths.issubset(pages):
        errors.append("Missing one or more site policy pages")
    if errors: raise SystemExit("\n".join(errors))
    print(f"PASS: {len(files)} pages; all internal asset/page links, metadata, canonicals, sitemap, game order and no outbound links validated.")
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("directory",type=Path);p.add_argument("--base-url",required=True);a=p.parse_args();validate(a.directory,a.base_url)
