"""
SEO build for the Coway agent site.  Run:  python seo_build.py
Safe to run again any time (after changing DOMAIN, prices in assets/data.js, or page copy below).

What it does
  1. Sets <title>, meta description and the top heading (H1 + intro line) of every page.
  2. Adds a managed SEO block to every <head>: canonical URL, social share preview
     (Open Graph / Twitter), font preloading and structured data (JSON-LD).
  3. Builds one static page per product: produk-<slug>.html (real URL + content Google can read).
  4. Writes sitemap.xml and robots.txt.
  5. Adds a version (?v=...) to CSS/JS links so phones never keep an old copy.
"""
import io, json, re, subprocess, html, datetime, pathlib

ROOT = pathlib.Path(__file__).parent
DOMAIN = "https://www.domain-anda.com"          # <-- CHANGE to your real domain before launch
OG_IMAGE = "https://images.unsplash.com/photo-1548839140-29a749e1cf4d?w=1200&h=630&q=75&auto=format&fit=crop"
TODAY = datetime.date.today().isoformat()

# ---- page copy: title (<=60), description (<=160), eyebrow, H1 (may contain <em>), intro line
PAGES = {
 "index.html": dict(
   t="Coway Malaysia: Penapis Air dari RM20/Bulan | Agen Sah",
   d="Penapis air & udara Coway dengan pemasangan dan servis percuma. NeoN dari RM20/bulan*. Semua harga ditunjuk. WhatsApp dan tempah hari ini.",
   crumb=None),
 "penapis-air.html": dict(
   t="Harga Penapis Air Coway 2026: 12 Model dari RM32/Bulan",
   d="Bandingkan 12 penapis air Coway: NeoN, Neo Plus, Villaem III, Core Plus & AIS. Panas, sejuk, ais. Pasang & servis percuma. Lihat harga penuh.",
   eb="12 model · dari RM32/bulan", h1="Penapis Air <em>Coway</em>",
   lead="Air panas, sejuk dan ais, terus dari paip. Atas meja atau berdiri, semuanya dihantar, dipasang dan diservis tanpa kos tambahan.",
   crumb="Penapis Air"),
 "penapis-udara.html": dict(
   t="Penapis Udara Coway 2026: Harga Sewa dari RM49/Bulan",
   d="Penapis udara Coway untuk bilik tidur hingga ruang tamu: Storm II, Lombok III, Studio, Suite. Tapis habuk, bau & jerebu. Sewa dari RM49/bulan.",
   eb="6 model · dari RM49/bulan", h1="Penapis Udara <em>Coway</em>",
   lead="Habuk, bau dan jerebu ditapis sebelum sampai ke paru-paru keluarga anda. Pilih ikut saiz ruang.",
   crumb="Penapis Udara"),
 "produk-lain.html": dict(
   t="Tilam, Kerusi Urut & Aircond Coway: Sewa dari RM49/Bulan",
   d="Tilam Prime & Elite, kerusi urut BEREX, aircond, washer dryer, penapis luar dan bidet Coway. Sewa bulanan dengan servis berkala percuma.",
   eb="Tilam · Kerusi urut · Aircond · Dobi", h1="Tilam, Kerusi Urut <em>&amp; lagi</em>",
   lead="Tidur lebih lena, badan lebih ringan. Sewa bulanan dari RM49, dengan servis berkala oleh Coway.",
   crumb="Produk Lain"),
 "promosi.html": dict(
   t="Promosi Coway Terkini: Penapis Air RM20/Bulan & Trade-in RM1",
   d="Promosi Coway terkini: penapis air & udara RM20/bulan untuk bulan-bulan pertama, rebat tilam & kerusi urut, trade-in RM1. Diterangkan dengan jelas.",
   eb="Dikemas kini setiap bulan", h1="Promosi Coway: <em>RM20</em> sebulan",
   lead="Berapa anda bayar, untuk berapa lama, dan apa berlaku selepas itu. Tiada huruf kecil yang tersembunyi.",
   crumb="Promosi"),
 "cara-sewa.html": dict(
   t="Cara Sewa Coway: Pelan 7+0, 5+0, 3+2 & Heart Service",
   d="Beza pelan sewa Coway 7+0, 5+0 dan 3+2, Heart Service vs Self Service, yuran dan penalti tamat awal, diterangkan dalam bahasa mudah.",
   eb="Panduan sewa", h1="Cara sewa Coway, <em>tanpa jargon.</em>",
   lead="Semua yang anda perlu tahu sebelum memilih pelan, dalam 3 minit bacaan.",
   crumb="Cara Sewa"),
 "faq.html": dict(
   t="Soalan Lazim Coway: Harga, Yuran, Servis & Penalti",
   d="Betul ke RM20 sebulan? Ada yuran pendaftaran? Boleh berhenti awal? Jawapan jujur kepada soalan paling kerap tentang sewaan Coway.",
   eb="13 soalan, jawapan jujur", h1="Soalan lazim <em>Coway</em>",
   lead="Harga, yuran, servis, penalti dan pemasangan. Jawapan sebelum anda perlu bertanya.",
   crumb="Soalan Lazim", faq=True),
 "hubungi.html": dict(
   t="Hubungi Agen Coway: WhatsApp untuk Harga & Tempahan",
   d="WhatsApp Health Planner Coway sah untuk sebut harga, promosi terkini dan tempahan. Biasanya dibalas dalam masa sejam, 9 pagi hingga 9 malam.",
   eb="Biasanya dibalas dalam sejam", h1="Satu mesej, <em>semua beres.</em>",
   lead="Cara paling cepat ialah WhatsApp. Atau isi borang dan saya akan hubungi anda.",
   crumb="Hubungi"),
 "pilih.html": dict(
   t="Penapis Air Coway Mana Sesuai? Cari Dalam 10 Saat",
   d="Jawab 3 soalan ringkas dan dapatkan cadangan penapis air Coway yang sesuai untuk saiz keluarga, keperluan dan ruang dapur anda.",
   eb="3 soalan · 10 saat", h1="Penapis yang <em>sesuai</em>, dalam 10 saat.",
   lead="Jawab 3 soalan ringkas. Kami cadangkan satu model, dengan harga sebenar.",
   crumb="Bantu Saya Pilih"),
 "trade-in.html": dict(
   t="Trade-in Penapis Air Lama ke Coway: Bayar RM1 Bulan Pertama",
   d="Tukar penapis air lama apa-apa jenama dengan Coway baharu. Bayar RM1 untuk bulan pertama. Lihat syarat dan model yang layak.",
   eb="Apa-apa jenama diterima", h1="Penapis lama? <em>Bayar RM1.</em>",
   lead="Tukar penapis lama apa-apa jenama dan bayar RM1 sahaja untuk bulan pertama.",
   crumb="Trade-in"),
 "tentang.html": dict(
   t="Tentang Saya: Health Planner Coway Sah di Malaysia",
   d="Kenali Health Planner Coway anda: satu kenalan untuk pilih model, tempahan dan urusan selepas pemasangan. Diproses melalui sistem rasmi Coway.",
   eb="Agen sah Coway", h1="Satu nombor, <em>untuk semua urusan.</em>",
   lead="Dari memilih model hingga selepas pemasangan, anda berurusan dengan orang yang sama.",
   crumb="Tentang"),
 "blog.html": dict(
   t="Jurnal Coway: Panduan Harga, Perbandingan & Tip Memilih",
   d="Panduan harga Coway 2026, perbandingan model penapis air dan udara, dan tip memilih yang betul untuk rumah anda.",
   eb="Jurnal", h1="Panduan, harga &amp; <em>perbandingan.</em>",
   lead="Artikel ringkas untuk bantu anda membuat pilihan yang betul.",
   crumb="Jurnal"),
 "blog-harga-coway-2026.html": dict(
   t="Harga Coway 2026: Senarai Penuh Semua Model (Dikemas Kini)",
   d="Senarai harga sewa bulanan dan beli terus Coway 2026 untuk semua penapis air, penapis udara, tilam dan kerusi urut, dalam satu jadual.",
   h1="Harga Coway 2026: <em>senarai penuh</em> semua model", keep_lead=True,
   crumb="Harga Coway 2026", parent=("Jurnal", "blog.html"), article=True),
 "blog-coway-vs-cuckoo.html": dict(
   t="Coway vs Cuckoo 2026: Harga Sewa & Mana Lebih Berbaloi",
   d="Coway NeoN vs Cuckoo King Top 2: harga sewa 7 tahun, beli terus, yuran pendaftaran dan servis, dengan angka sebenar. Pilih yang betul.",
   h1="Coway vs Cuckoo 2026: <em>mana lebih berbaloi?</em>", keep_lead=True,
   crumb="Coway vs Cuckoo", parent=("Jurnal", "blog.html"), article=True, faq=True),
 "blog-ro-vs-nanotrap.html": dict(
   t="RO atau Nanotrap? Beza Coway NeoN vs Neo Plus (2026)",
   d="Beza penapis RO dan Nanotrap Coway: mineral, saiz, harga dan siapa patut pilih NeoN atau Neo Plus. Penerangan mudah dengan jadual.",
   h1="RO atau Nanotrap? <em>NeoN vs Neo Plus</em>", keep_lead=True,
   crumb="RO vs Nanotrap", parent=("Jurnal", "blog.html"), article=True, faq=True),
 "blog-penapis-air-terbaik-2026.html": dict(
   t="Penapis Air Terbaik 2026 di Malaysia: 5 Pilihan Coway",
   d="Penapis air terbaik 2026 ikut keperluan: paling jimat, keluarga besar, ada ais, untuk pejabat. Harga sewa sebenar dan 5 soalan sebelum memilih.",
   h1="Penapis air terbaik 2026: <em>5 pilihan</em> ikut keperluan", keep_lead=True,
   crumb="Penapis Air Terbaik 2026", parent=("Jurnal", "blog.html"), article=True, faq=True),
 "blog-promosi-rm20.html": dict(
   t="Promosi Coway RM20: Berapa Sebenarnya Anda Bayar? (2026)",
   d="RM20 sebulan untuk berapa lama? Kiraan penuh NeoN pelan 7+0, 5+0 dan 3+2, berapa anda jimat, dan 3 soalan sebelum tempah.",
   h1="Promosi RM20: <em>apa sebenarnya</em> anda bayar", keep_lead=True,
   crumb="Promosi RM20", parent=("Jurnal", "blog.html"), article=True, faq=True),
 "blog-heart-vs-self-service.html": dict(
   t="Heart Service vs Self Service Coway: Mana Berbaloi?",
   d="Beza Heart Service dan Self Service Coway: apa yang anda dapat, beza harga sebulan (hanya RM5 untuk NeoN) dan siapa patut pilih yang mana.",
   h1="Heart Service atau <em>Self Service?</em>", keep_lead=True,
   crumb="Heart vs Self Service", parent=("Jurnal", "blog.html"), article=True, faq=True),
 "blog-penapis-udara-saiz-bilik.html": dict(
   t="Penapis Udara Coway Ikut Saiz Bilik: Panduan Memilih",
   d="Cara kira saiz bilik dan pilih penapis udara Coway yang sesuai: Studio, Storm II, Lombok III, Suite atau Noble II. Termasuk tip musim jerebu.",
   h1="Pilih penapis udara <em>ikut saiz bilik</em>", keep_lead=True,
   crumb="Penapis Udara Ikut Saiz Bilik", parent=("Jurnal", "blog.html"), article=True, faq=True),
 "blog-rumah-sewa-pelan-3-2.html": dict(
   t="Rumah Sewa? Kenapa Pelan Coway 3+2 Paling Sesuai",
   d="Pelan 3+2 Coway: wajib 3 tahun sahaja, pulang tanpa penalti selepas itu. Bandingkan jumlah bayaran dengan 7+0 dan 5+0, serta tip untuk penyewa.",
   h1="Tinggal rumah sewa? <em>Pilih pelan 3+2.</em>", keep_lead=True,
   crumb="Rumah Sewa: Pelan 3+2", parent=("Jurnal", "blog.html"), article=True, faq=True),
 "bandingkan.html": dict(
   t="Bandingkan Model Coway: Harga & Ciri Sebelah-Menyebelah",
   d="Bandingkan sehingga 3 model Coway: harga sewa, harga beli terus, ciri dan kesesuaian, sebelah-menyebelah.",
   eb="Sehingga 3 model", h1="Bandingkan model <em>Coway</em>",
   lead="Lihat perbezaan harga dan ciri sebelah-menyebelah.",
   crumb="Bandingkan", noindex=True),
 "privasi.html": dict(
   t="Notis Privasi (PDPA) & Terma Penggunaan",
   d="Notis privasi PDPA dan terma penggunaan laman Health Planner Coway ini.",
   crumb="Privasi"),
 "produk.html": dict(t="Produk Coway: Harga & Pakej Sewa", d="Harga dan pakej sewa produk Coway.", noindex=True, crumb=None),
}

def load_data():
    js = (ROOT / "assets/data.js").read_text(encoding="utf-8")
    out = subprocess.run(["node", "-e", "global.window={};eval(require('fs').readFileSync(0,'utf8'));process.stdout.write(JSON.stringify({S:window.SITE,P:window.PRODUCTS}))"],
                         input=js, capture_output=True, text=True, encoding="utf-8", check=True).stdout
    d = json.loads(out); return d["S"], d["P"]

def rm(v): return ("RM%s" % format(v, ",")) if isinstance(v, int) else ("RM%.2f" % v)
def esc(s): return html.escape(s, quote=True)
def strip(s): return re.sub(r"<[^>]+>", "", html.unescape(s)).strip()

def head_block(url, title, desc, ld, noindex=False):
    tags = [
      '<!--seo-->',
      f'<link rel="canonical" href="{url}">' if not noindex else '<meta name="robots" content="noindex,follow">',
      '<meta name="theme-color" content="#0d2128">',
      f'<meta property="og:type" content="website"><meta property="og:locale" content="ms_MY"><meta property="og:site_name" content="Coway Health Planner">',
      f'<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{OG_IMAGE}">',
      '<meta name="twitter:card" content="summary_large_image">',
      '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
      '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&family=Instrument+Serif:ital@0;1&display=swap">',
    ]
    for item in ld:
        tags.append('<script type="application/ld+json">' + json.dumps(item, ensure_ascii=False) + '</script>')
    tags.append('<!--/seo-->')
    return "\n".join(tags)

def crumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": f"{DOMAIN}/{u}" if u else DOMAIN + "/"} for i, (n, u) in enumerate(items)]}

def apply_head(s, title, desc, block):
    s = re.sub(r"<title>.*?</title>", f"<title>{esc(title)}</title>", s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(desc)}">', s, count=1)
    s = re.sub(r"\n?<!--seo-->.*?<!--/seo-->", "", s, flags=re.S)
    return re.sub(r'<link rel="stylesheet" href="assets/style\.css(\?v=[0-9a-f]+)?">', lambda m: block + "\n" + m.group(0), s, count=1)

def main():
    S, P = load_data()
    urls = []
    for f, c in PAGES.items():
        p = ROOT / f; s = p.read_text(encoding="utf-8")
        url = DOMAIN + "/" + ("" if f == "index.html" else f)
        ld = []
        if f == "index.html":
            ld.append({"@context": "https://schema.org", "@type": "WebSite", "name": "Coway Health Planner", "url": DOMAIN + "/", "inLanguage": "ms-MY"})
        if c.get("crumb"):
            chain = [("Utama", "")] + ([c["parent"]] if c.get("parent") else []) + [(c["crumb"], f)]
            ld.append(crumbs(chain))
        if c.get("faq") or f == "index.html":
            qa = re.findall(r"<details[^>]*><summary>(.*?)</summary><p>(.*?)</p></details>", s, re.S)
            ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in qa]})
        if c.get("article"):
            ld.append({"@context": "https://schema.org", "@type": "Article", "headline": strip(c["h1"]), "inLanguage": "ms-MY",
                       "dateModified": TODAY, "image": OG_IMAGE, "mainEntityOfPage": url, "author": {"@type": "Person", "name": "Coway Health Planner"}})
        s = apply_head(s, c["t"], c["d"], head_block(url, c["t"], c["d"], ld, c.get("noindex")))
        if c.get("h1"):  # rewrite the dark page-hero heading
            def hero(m):
                inner = (f'<div class="eyebrow">{c["eb"]}</div>\n  ' if c.get("eb") else "") + f'<h1>{c["h1"]}</h1>'
                if c.get("keep_lead"): return inner + m.group(3)
                return inner + (f'<p class="lead">{c["lead"]}</p>' if c.get("lead") else m.group(3))
            s = re.sub(r'(<div class="phero"><div class="wrap">\s*)(?:<div class="eyebrow">.*?</div>\s*)?<h1>.*?</h1>(\s*)(<p class="lead">.*?</p>)?',
                       lambda m: m.group(1) + hero(m), s, count=1, flags=re.S)
        p.write_text(s, encoding="utf-8")
        if not c.get("noindex"): urls.append((url, "1.0" if f == "index.html" else "0.8"))

    # ---- one static page per product
    tpl = (ROOT / "produk.html").read_text(encoding="utf-8")
    tpl = re.sub(r"\n?<!--seo-->.*?<!--/seo-->", "", tpl, flags=re.S)
    catname = {"air": ("Penapis Air", "penapis-air.html"), "udara": ("Penapis Udara", "penapis-udara.html"), "lain": ("Produk Lain", "produk-lain.html")}
    for x in P:
        f = f"produk-{x['slug']}.html"; url = f"{DOMAIN}/{f}"
        price = f"dari {rm(x['from'])}/bulan" if x.get("from") else "harga atas permintaan"
        code = "" if x["code"] in (x["type"],) or " " in x["code"] else " " + x["code"]
        t = f"Coway {x['name']}{code}: Harga Sewa {price.replace('dari ','dari ')}"
        if len(t) > 60: t = f"Coway {x['name']}: Harga Sewa {price}"
        if len(t) > 60: t = f"Coway {x['name']}: {price}"
        d = f"{x['tagline']} Sewa {price}" + (f" atau beli {rm(x['outright'])}" if x.get("outright") else "") + ". Pemasangan & servis percuma. Lihat semua pakej."
        if len(d) > 160: d = f"{x['tagline']} Sewa {price}. Pemasangan & servis percuma."
        prod = {"@context": "https://schema.org", "@type": "Product", "name": f"Coway {x['name']}", "brand": {"@type": "Brand", "name": "Coway"},
                "description": x["tagline"], "image": OG_IMAGE, "category": x["type"]}
        if " " not in x["code"]: prod["mpn"] = x["code"]
        if x.get("outright"): prod["offers"] = {"@type": "Offer", "priceCurrency": "MYR", "price": x["outright"], "availability": "https://schema.org/InStock", "url": url}
        ld = [prod, crumbs([("Utama", ""), catname[x["cat"]], (x["name"], f)])]
        s = apply_head(tpl, t, d, head_block(url, t, d, ld))
        s = s.replace('<body data-nav="none">', f'<body data-nav="{catname[x["cat"]][1]}" data-slug="{x["slug"]}">')
        static = (f'<div><h1>Coway {esc(x["name"])}</h1><div class="code">{esc(x["code"])} · {esc(x["type"])}</div>'
                  f'<p class="tagline">{esc(x["tagline"])}</p><p>Sewa {price}'
                  + (f', beli terus {rm(x["outright"])}' if x.get("outright") else "") + '. Penghantaran, pemasangan dan servis percuma.</p></div>')
        s = s.replace('<div class="pd" id="pd"></div>', f'<div class="pd" id="pd">{static}</div>')
        s = s.replace('<table class="spec" id="specs"></table>', '<table class="spec" id="specs">' + "".join(f"<tr><td>{esc(a)}</td><td>{esc(b)}</td></tr>" for a, b in x["specs"]) + "</table>")
        s = s.replace('<div class="feat" id="features"></div>', '<div class="feat" id="features">' + "".join(f"<div><h3>{esc(a)}</h3><p>{esc(b)}</p></div>" for a, b in x["features"]) + "</div>")
        (ROOT / f).write_text(s, encoding="utf-8")
        urls.append((url, "0.7"))

    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        "".join(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n" for u, pr in urls) + "</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /assets/*.bak.*\n\nSitemap: {DOMAIN}/sitemap.xml\n", encoding="utf-8")
    stamp_assets()
    print(f"OK: {len(PAGES)} pages updated, {len(P)} product pages, {len(urls)} URLs in sitemap")

def stamp_assets():
    """Add ?v=<content hash> to the CSS/JS links in every page, so phones fetch new files after each update."""
    import hashlib
    for name in ("style.css", "site.js", "data.js"):
        v = hashlib.md5((ROOT / "assets" / name).read_bytes()).hexdigest()[:8]
        for page in ROOT.glob("*.html"):
            s = page.read_text(encoding="utf-8")
            n = re.sub(rf'assets/{re.escape(name)}(\?v=[0-9a-f]+)?"', f'assets/{name}?v={v}"', s)
            if n != s: page.write_text(n, encoding="utf-8")

if __name__ == "__main__":
    main()
