#!/usr/bin/env python3
"""Build the UrPick page.

  python3 tools/build.py            -> index.html   (single file, media inlined; used for the artifact preview)
  python3 tools/build.py --deploy   -> site/        (full HTML document + assets/ as separate files; deploy this folder)

The deploy build drops the internal build-notes bar and the build-note blocks.
"""
import base64
import glob
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
src = open(os.path.join(ROOT, "index.src.html")).read()
deploy = "--deploy" in sys.argv

photos = sorted(glob.glob(os.path.join(ROOT, "assets", "photos", "*.jpg")))
rules = []
import json

def public_cfg(cfg):
    """Strip internal-only blocks before a config is embedded in a public page.
    `pricing` holds the locked launch prices; it stays out of the HTML until `pricing.display` is true."""
    cfg = dict(cfg)
    pr = cfg.get("pricing")
    if isinstance(pr, dict) and not pr.get("display"):
        cfg.pop("pricing", None)
    return cfg

_landing_cfgs = {}
for _cp in sorted(glob.glob(os.path.join(ROOT, "landing", "*.json"))):
    _c = public_cfg(json.load(open(_cp, encoding="utf-8"))); _landing_cfgs[_c["slug"]] = _c
src = src.replace("{{LANDING_PRODUCTS_JSON}}", json.dumps(_landing_cfgs, ensure_ascii=False).replace("</", "<\\/"))
for path in photos:
    name = os.path.splitext(os.path.basename(path))[0]
    if name.startswith("cat-cave-"):   # product photos are referenced by <img src>, not as CSS backgrounds
        continue
    if deploy:
        rules.append(f".photo-{name}{{background-image:url('assets/photos/{name}.jpg')}}")
    else:
        with open(path, "rb") as f:
            uri = "data:image/jpeg;base64," + base64.b64encode(f.read()).decode()
        rules.append(f".photo-{name}{{background-image:url('{uri}')}}")
block = "<style>\n" + "\n".join(rules) + "\n</style>\n"
out = src.replace("</style>\n", "</style>\n" + block, 1)

def video(m):
    name = m.group(1)
    return f"assets/video/{name}.mp4"   # referenced, not inlined: the preview sits next to assets/, and inlining a multi-MB video bloated index.html
out = re.sub(r"\{\{VIDEO:([a-z0-9-]+)\}\}", video, out)

if not deploy:
    open(os.path.join(ROOT, "index.html"), "w").write(out)
    print(f"index.html written: {len(out) // 1024} KB, {len(rules)} photos inlined")
    sys.exit(0)

# ── deploy: strip internal chrome, wrap in a full document, copy assets ──
out = re.sub(r'<div class="mockbar">.*?</div>\s*</div>\n', "", out, count=1, flags=re.S)
out = re.sub(r'\s*<div class="note">.*?</div>', "", out, flags=re.S)
out = out.replace('<meta charset="utf-8">\n', "", 1)
SITE_URL = "https://urpick.shop"   # public domain (bought 19 Nov 2026); absolute URLs only where crawlers need them
META_DOMAIN_VERIFICATION = "0v1yipn73qzmc195yte6qe2lb6kg33"      # content of Meta's facebook-domain-verification tag; empty = tag not emitted
META_TAG = f'<meta name="facebook-domain-verification" content="{META_DOMAIN_VERIFICATION}">\n' if META_DOMAIN_VERIFICATION else ""
title = re.search(r"<title>(.*?)</title>", out).group(1)
out = out.replace(f"<title>{title}</title>\n", "", 1)
head = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="UrPick — everyday essentials for pets and the people who love them. Coming soon.">
<meta property="og:title" content="{title}">
<meta property="og:description" content="Everyday essentials for pets and the people who love them.">
<meta property="og:image" content="{SITE_URL}/assets/photos/hero-household.jpg">
<meta property="og:url" content="{SITE_URL}/">
<link rel="canonical" href="{SITE_URL}/">
{META_TAG}<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preload" as="image" href="assets/photos/hero-household.jpg" fetchpriority="high">
</head>
<body>
"""
doc = head + out + "\n</body>\n</html>\n"

site = os.path.join(ROOT, "site")
shutil.rmtree(site, ignore_errors=True)
os.makedirs(os.path.join(site, "assets", "photos"))
os.makedirs(os.path.join(site, "assets", "video"))
for path in photos:
    shutil.copy(path, os.path.join(site, "assets", "photos"))
for path in glob.glob(os.path.join(ROOT, "assets", "video", "*")):
    shutil.copy(path, os.path.join(site, "assets", "video"))
favicon = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#2F4A3A"/><text x="32" y="43" text-anchor="middle" font-family="Georgia,serif" font-size="34" font-weight="600" fill="#FAF6EF">U</text></svg>"""
open(os.path.join(site, "assets", "favicon.svg"), "w").write(favicon)
open(os.path.join(site, "index.html"), "w").write(doc)

# ── Product landing pages: landing/<slug>.json + landing/template.html → site/products/<slug>/index.html ──
import json
landing_tpl = os.path.join(ROOT, "landing", "template.html")
landing_pages = []
if os.path.exists(landing_tpl):
    tpl = open(landing_tpl, encoding="utf-8").read()
    for cfg_path in sorted(glob.glob(os.path.join(ROOT, "landing", "*.json"))):
        cfg = public_cfg(json.load(open(cfg_path, encoding="utf-8")))
        def render(base):
            page = tpl.replace("{{PRODUCT_JSON}}", json.dumps(cfg, ensure_ascii=False).replace("</", "<\\/"))
            desc = cfg["angles"][cfg["defaultAngle"]]["sub"]
            og = (base + cfg["media"]["hero"]["src"]) if cfg["media"]["hero"].get("src") else base + "/assets/photos/hero-household.jpg"
            og = (SITE_URL + cfg["media"]["hero"]["src"]) if cfg["media"]["hero"].get("src") else SITE_URL + "/assets/photos/hero-household.jpg"
            return (page.replace("{{TITLE}}", f'{cfg["name"]} · {cfg["brand"]}').replace("{{DESCRIPTION}}", desc)
                        .replace("{{OG_IMAGE}}", og).replace("{{CANONICAL}}", SITE_URL + cfg["route"]).replace("{{META_TAG}}", META_TAG).replace("{{BASE}}", base))
        out_dir = os.path.join(site, "products", cfg["slug"]); os.makedirs(out_dir, exist_ok=True)
        open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8").write(render(""))
        landing_pages.append((cfg["slug"], render))
open(os.path.join(site, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
urls = [SITE_URL + "/"] + [SITE_URL + "/products/" + slug for slug, _ in landing_pages]
open(os.path.join(site, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
api_src = os.path.join(ROOT, "api")   # Vercel serverless functions (api/subscribe.js) deploy with the static site
if os.path.isdir(api_src):
    shutil.copytree(api_src, os.path.join(site, "api"))
open(os.path.join(site, "vercel.json"), "w").write('{\n  "framework": null,\n  "buildCommand": null,\n  "installCommand": null,\n  "outputDirectory": null,\n  "cleanUrls": true,\n  "headers": [\n    { "source": "/assets/(.*)", "headers": [{ "key": "Cache-Control", "value": "public, max-age=31536000, immutable" }] }\n  ]\n}\n')
# mirror into the repo's Next.js public/ folder so the existing Vercel deployment serves it at /urpick/
pub = os.path.normpath(os.path.join(ROOT, "..", "..", "public", "urpick"))
if os.path.isdir(os.path.dirname(pub)):
    shutil.rmtree(pub, ignore_errors=True)
    shutil.copytree(site, pub, ignore=shutil.ignore_patterns("vercel.json", "api"))   # the mirror has no serverless runtime; never ship function source as a static file
    for slug, render in landing_pages:   # the mirror lives under /urpick/, so its landing pages need that base path
        open(os.path.join(pub, "products", slug, "index.html"), "w", encoding="utf-8").write(render("/urpick"))
    print(f"mirrored to {os.path.relpath(pub, os.path.join(ROOT, '..', '..'))}/")
total = sum(os.path.getsize(os.path.join(dp, f)) for dp, _, fs in os.walk(site) for f in fs)
print(f"site/ written: index.html {len(doc) // 1024} KB, folder {total // 1024} KB, mock bar and notes stripped; landing pages: " + ", ".join("/products/" + s for s, _ in landing_pages))
