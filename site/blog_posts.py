"""
Writes the Jurnal (blog) articles as static HTML.  Run:  python blog_posts.py  then  python seo_build.py
Edit the copy below and run both again. Prices come from assets/data.js where possible.
"""
import pathlib, html
from seo_build import load_data, rm

ROOT = pathlib.Path(__file__).parent
UPDATED = "17 Disember 2026"
S, P = load_data()
M = {p["slug"]: p for p in P}

def link(slug, text=None):
    p = M[slug]
    return f'<a href="produk-{slug}.html" style="color:var(--blue);font-weight:600">{html.escape(text or p["name"])}</a>'

def price(slug): return rm(M[slug]["from"])

def page(fname, h1, read, body, faqs, wa, related):
    faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)
    rel = "".join(f'<li><a href="{u}" style="color:var(--blue);font-weight:600">{t}</a></li>' for u, t in related)
    out = f"""<!doctype html>
<html lang="ms"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(h1)}</title>
<meta name="description" content="">
<link rel="stylesheet" href="assets/style.css">
</head><body data-nav="blog.html">
<div class="phero"><div class="wrap" style="max-width:760px">
  <h1>{h1}</h1>
  <p class="lead">Dikemas kini {UPDATED} · {read} minit bacaan</p>
</div></div>
<section><div class="wrap article">
{body}
  <h2>Soalan lazim</h2>
  <div class="faq" style="margin:0">{faq_html}</div>
  <h2>Baca juga</h2>
  <ul>{rel}</ul>
  <div class="band" style="margin-top:32px"><div><h2>Masih tak pasti?</h2><p>WhatsApp saya. Saya bantu pilih ikut bajet dan saiz keluarga anda.</p></div><a class="btn btn-wa" data-wa="{html.escape(wa)}"><span data-icon="wa"></span>WhatsApp saya</a></div>
</div></section>
<script src="assets/data.js"></script>
<script src="assets/site.js"></script>
</body></html>
"""
    (ROOT / fname).write_text(out, encoding="utf-8")

ALL = [("blog-harga-coway-2026.html", "Harga Coway 2026: senarai penuh semua model"),
       ("blog-coway-vs-cuckoo.html", "Coway vs Cuckoo: mana lebih berbaloi?"),
       ("blog-ro-vs-nanotrap.html", "RO atau Nanotrap? NeoN vs Neo Plus"),
       ("blog-penapis-air-terbaik-2026.html", "Penapis air terbaik 2026: 5 pilihan ikut keperluan"),
       ("blog-promosi-rm20.html", "Promosi RM20: apa sebenarnya anda bayar"),
       ("blog-heart-vs-self-service.html", "Heart Service atau Self Service?"),
       ("blog-penapis-udara-saiz-bilik.html", "Pilih penapis udara mengikut saiz bilik"),
       ("blog-rumah-sewa-pelan-3-2.html", "Tinggal rumah sewa? Pilih pelan 3+2")]
def others(me, n=4):
    rest = [x for x in ALL if x[0] != me]
    i = [x[0] for x in ALL].index(me)
    return (rest[i:] + rest[:i])[:n]   # the next few posts, so every post gets linked from somewhere

# ---------------------------------------------------------------- 1. Coway vs Cuckoo
page("blog-coway-vs-cuckoo.html",
 "Coway vs Cuckoo 2026: <em>mana lebih berbaloi?</em>", 6, f"""
  <p><b>Jawapan ringkas:</b> kedua-duanya jenama Korea yang baik, dan harga sewa model asas hampir sama (sekitar RM55 hingga RM60 sebulan untuk pelan 7 tahun). Beza sebenar terletak pada <b>pilihan model, cara servis dan promosi semasa</b>. Artikel ini membandingkan kedua-duanya dengan angka sebenar, supaya anda boleh semak sendiri.</p>
  <p class="fine" style="padding:14px 18px;border-left:3px solid var(--blue);background:var(--soft)">Pendedahan: saya Health Planner Coway, jadi saya ada kepentingan. Sebab itu setiap angka Cuckoo di bawah diambil dari laman rasmi Cuckoo Malaysia, dan saya senaraikan juga bila Cuckoo mungkin pilihan yang lebih sesuai untuk anda.</p>

  <h2>Perbandingan harga: model asas panas &amp; sejuk</h2>
  <div class="scroll-x"><table class="ctable">
    <tr><th></th><th>Coway NeoN</th><th>Cuckoo King Top 2</th></tr>
    <tr><td>Sewa 7 tahun</td><td>{price('neon')}/bulan (Self Service) · RM59 (Heart Service)</td><td>RM58/bulan (GOOODPLAN)</td></tr>
    <tr><td>Sewa 5 tahun</td><td>RM74 hingga RM79/bulan</td><td>RM82/bulan (tahun 1–3), RM77 (tahun 4–5)</td></tr>
    <tr><td>Beli terus</td><td>{rm(M['neon']['outright'])}</td><td>RM3,650</td></tr>
    <tr><td>Promosi bulan awal</td><td>RM20/bulan untuk 3 hingga 7 bulan pertama*</td><td>Bergantung kempen semasa</td></tr>
    <tr><td>Servis &amp; waranti</td><td>Sepanjang tempoh sewa</td><td>Sepanjang tempoh sewa</td></tr>
  </table></div>
  <p class="fine">*Tertakluk kepada promosi bulan semasa. Harga Cuckoo dari laman produk rasmi Cuckoo Malaysia dan boleh berubah, jadi semak dengan wakil Cuckoo sebelum membuat keputusan.</p>
  <p>Untuk sewa 7 tahun, beza bulanan antara kedua-duanya kecil sahaja. Yang lebih besar ialah promosi: jika Coway sedang menawarkan RM20 untuk 7 bulan pertama, anda jimat kira-kira RM270 berbanding bayar harga penuh dari bulan pertama.</p>

  <h2>Yuran yang orang jarang tanya</h2>
  <p>Coway mengenakan <b>yuran pendaftaran sewaan RM200</b> dan bayaran sewa sebulan di hadapan, menurut soalan lazim rasmi Coway. Sesetengah promosi mengecualikan yuran ini. Apa pun jenama yang anda pilih, tanya tiga perkara ini sebelum tandatangan:</p>
  <ul><li>Ada yuran pendaftaran atau deposit? Berapa?</li><li>Berapa penalti jika saya tamatkan kontrak awal?</li><li>Harga promosi itu untuk berapa bulan, dan berapa selepas itu?</li></ul>

  <h2>Pilihan model</h2>
  <p>Coway ada 12 model penapis air di Malaysia, dari {link('cinnamon')} yang paling jimat ({price('cinnamon')}/bulan) hingga model ais seperti {link('ais')} dan {link('icon-ice')}, serta model berdiri untuk pejabat seperti {link('core-plus')}. Cuckoo juga mempunyai pelbagai model, termasuk model air panas 100°C dan model air beralkali ringan.</p>
  <p>Jika anda sudah tahu mahukan ciri tertentu (contohnya air alkali), semak siapa yang menawarkannya. Jika anda hanya mahu air panas, sejuk dan biasa yang bersih, kedua-dua jenama boleh memenuhi keperluan anda.</p>

  <h2>Servis: Heart Service vs Self Service</h2>
  <p>Coway memberi dua pilihan. <b>Heart Service</b>: juruteknik datang menukar penapis dan mencuci mesin. Untuk penapis air, Coway menyatakan servis penyelenggaraan setiap 2 bulan sepanjang tempoh sewa. <b>Self Service</b>: penapis dihantar ke rumah dan anda tukar sendiri, dengan bayaran bulanan lebih rendah. Baca beza penuh di <a href="cara-sewa.html" style="color:var(--blue);font-weight:600">Cara Sewa</a>.</p>

  <h2>Jadi, mana satu?</h2>
  <div class="two" style="gap:20px;margin:8px 0 24px">
    <div style="padding:22px;border-radius:18px;background:var(--soft)"><b>Pilih Coway jika</b><ul style="margin-top:10px"><li>Anda mahu pilihan model paling banyak</li><li>Promosi RM20 sedang berjalan</li><li>Anda mahu pilihan Self Service yang lebih murah</li><li>Anda mahu tukar penapis lama melalui <a href="trade-in.html" style="color:var(--blue)">trade-in RM1</a></li></ul></div>
    <div style="padding:22px;border-radius:18px;background:var(--soft)"><b>Cuckoo mungkin lebih sesuai jika</b><ul style="margin-top:10px"><li>Anda mahu ciri khusus seperti air alkali</li><li>Kempen Cuckoo bulan itu lebih murah untuk model yang anda mahu</li><li>Anda sudah biasa dengan servis Cuckoo</li></ul></div>
  </div>
""",
 [("Coway atau Cuckoo, mana lebih murah?", "Untuk sewa 7 tahun model asas, hampir sama: Coway NeoN dari RM54 hingga RM59 sebulan, Cuckoo King Top 2 RM58 sebulan. Promosi bulan semasa biasanya menjadi penentu."),
  ("Boleh tukar dari Cuckoo ke Coway?", "Boleh. Melalui program trade-in, anda boleh tukar penapis lama apa-apa jenama dan bayar RM1 untuk bulan pertama. Semak dahulu penalti kontrak lama anda."),
  ("Ada yuran pendaftaran untuk sewa Coway?", "Ya, yuran pendaftaran sewaan RM200 dan sewa sebulan di hadapan, tetapi sesetengah promosi mengecualikan yuran RM200 ini.")],
 "Hi, saya sedang bandingkan Coway dan Cuckoo. Boleh bantu?", others("blog-coway-vs-cuckoo.html"))

# ---------------------------------------------------------------- 2. RO vs Nanotrap
page("blog-ro-vs-nanotrap.html",
 "RO atau Nanotrap? <em>NeoN vs Neo Plus</em>", 5, f"""
  <p><b>Jawapan ringkas:</b> pilih <b>RO</b> ({link('neo-plus')}) jika anda mahukan air yang hampir bebas sepenuhnya daripada bahan terlarut. Pilih <b>Nanotrap</b> ({link('neon')}) jika anda mahukan mesin kecil yang mengekalkan mineral semula jadi dalam air, dengan penapis yang tahan lebih lama.</p>

  <h2>Apa itu RO (Reverse Osmosis)?</h2>
  <p>RO menolak air melalui membran yang sangat halus. Hampir semua bahan terlarut, termasuk logam berat, garam dan juga mineral seperti kalsium dan magnesium, ditapis keluar. Hasilnya air yang sangat tulen, diukur sebagai TDS (jumlah pepejal terlarut) yang rendah.</p>
  <p>Kelemahannya: mineral semula jadi turut dibuang, dan sistem RO biasanya memerlukan tangki simpanan.</p>

  <h2>Apa itu Nanotrap?</h2>
  <p>Nanotrap ialah penapis Coway yang menggunakan daya elektromagnet positif untuk memerangkap virus, bakteria dan zarah halus. Ia tidak membuang mineral terlarut seperti RO, jadi rasa air lebih dekat kepada air semula jadi.</p>
  <p>Di Amerika Syarikat, Coway menyatakan penapis Nanotrap disahkan untuk zarah halus, manakala sistem RO disahkan untuk mengurangkan TDS dan kekerasan air. Kedua-duanya mengurangkan rasa dan bau.</p>

  <h2>Perbandingan sebelah-menyebelah</h2>
  <div class="scroll-x"><table class="ctable">
    <tr><th></th><th>NeoN (Nanotrap)</th><th>Neo Plus (RO)</th></tr>
    <tr><td>Sewa dari</td><td>{price('neon')}/bulan</td><td>{price('neo-plus')}/bulan</td></tr>
    <tr><td>Beli terus</td><td>{rm(M['neon']['outright'])}</td><td>{rm(M['neo-plus']['outright'])}</td></tr>
    <tr><td>Mineral dalam air</td><td>Dikekalkan</td><td>Kebanyakannya dibuang</td></tr>
    <tr><td>Fungsi</td><td>Panas · Sejuk · Biasa</td><td>Panas · Sejuk · Biasa</td></tr>
    <tr><td>Saiz</td><td>Kecil, sesuai dapur sempit</td><td>Lebih besar, tangki lebih besar</td></tr>
    <tr><td>Paling sesuai untuk</td><td>Pasangan &amp; keluarga kecil, kawasan air paip bersih</td><td>Keluarga besar, kawasan air paip yang meragukan</td></tr>
  </table></div>

  <h2>Mana satu untuk rumah anda?</h2>
  <ul>
    <li><b>Air paip di kawasan anda keruh atau berbau?</b> RO memberi lapisan perlindungan paling tinggi. Anda juga boleh pertimbangkan {link('outdoor-filter', 'penapis luar')} untuk menapis air sebelum masuk ke rumah.</li>
    <li><b>Dapur kecil, atau duduk di kondominium?</b> NeoN kecil dan tidak memerlukan tangki air biasa.</li>
    <li><b>Risau kehilangan mineral?</b> Kebanyakan mineral kita datang daripada makanan, bukan air, tetapi jika anda lebih suka air yang mengekalkan mineral, pilih Nanotrap.</li>
    <li><b>Bajet paling rendah?</b> Beza bulanan antara kedua-duanya hanya sekitar RM5. Pilih berdasarkan keperluan, bukan harga.</li>
  </ul>
  <p>Masih ragu-ragu? Cuba <a href="pilih.html" style="color:var(--blue);font-weight:600">Bantu Saya Pilih</a>: 3 soalan, 10 saat.</p>
""",
 [("Air RO selamat diminum setiap hari?", "Ya. Air RO selamat diminum. Ia cuma mengandungi kurang mineral, dan kebanyakan mineral harian kita datang daripada makanan."),
  ("NeoN guna penapis RO?", "Tidak. NeoN menggunakan Coway Nanotrap dan penapis Plus Inno-Sense. Model Coway dengan RO ialah Neo Plus."),
  ("Mana lebih murah, NeoN atau Neo Plus?", f"Harga sewa hampir sama: NeoN dari {price('neon')} dan Neo Plus dari {price('neo-plus')} sebulan untuk pelan 7 tahun.")],
 "Hi, saya keliru antara NeoN (Nanotrap) dan Neo Plus (RO). Boleh bantu?", others("blog-ro-vs-nanotrap.html"))

# ---------------------------------------------------------------- 3. Best of 2026
picks = [
 ("cinnamon", "Paling jimat", "Untuk yang mahukan air bersih setiap hari pada harga paling rendah. Pam booster terbina dalam membantu di kawasan yang tekanan airnya rendah."),
 ("neon", "Terbaik secara keseluruhan", "Panas, sejuk dan biasa dalam badan yang kecil. Pilihan paling seimbang antara harga, saiz dan ciri untuk kebanyakan rumah."),
 ("villaem-3", "Untuk keluarga besar", "Tangki 11.4L dan 6 tahap suhu panas. Sesuai untuk rumah yang selalu membancuh susu, kopi dan masak."),
 ("ais", "Dengan pembuat ais", "Buat ais sendiri, terus dari air yang ditapis. Sesuai untuk keluarga yang selalu beli ais atau suka minuman sejuk."),
 ("core-plus", "Untuk pejabat &amp; ruang sibuk", "Model berdiri dengan kapasiti besar dan tahan lasak, untuk pantri pejabat, kedai atau surau."),
]
cards = "".join(f"""
  <h2>{i+1}. {M[s]['name']}: {label}</h2>
  <p><b>Sewa dari {price(s)}/bulan</b>{(' · beli terus ' + rm(M[s]['outright'])) if M[s].get('outright') else ''} · {html.escape(M[s]['code'])}</p>
  <p>{why}</p>
  <p>{link(s, 'Lihat pakej ' + M[s]['name'] + ' →')}</p>""" for i, (s, label, why) in enumerate(picks))

page("blog-penapis-air-terbaik-2026.html",
 "Penapis air terbaik 2026: <em>5 pilihan</em> ikut keperluan", 6, f"""
  <p><b>Jawapan ringkas:</b> tiada satu penapis air yang terbaik untuk semua orang. Yang terbaik ialah yang sesuai dengan <b>saiz keluarga, ruang dapur dan bajet</b> anda. Berikut 5 pilihan Coway mengikut keperluan, dengan harga sebenar.</p>

  <h2>Senarai ringkas</h2>
  <div class="scroll-x"><table class="ctable">
    <tr><th>Keperluan</th><th>Model</th><th>Sewa dari</th></tr>
    {''.join(f"<tr><td>{label}</td><td>{link(s)}</td><td>{price(s)}/bulan</td></tr>" for s, label, _ in picks)}
  </table></div>
  {cards}

  <h2>5 soalan sebelum memilih</h2>
  <ul>
    <li><b>Berapa orang di rumah?</b> 1 hingga 3 orang, model kecil seperti NeoN sudah cukup. 5 orang ke atas, pilih tangki besar.</li>
    <li><b>Perlu air panas, sejuk atau ais?</b> Setiap fungsi tambahan menaikkan harga bulanan.</li>
    <li><b>Berapa ruang di dapur?</b> Ukur ruang di sebelah sinki sebelum memilih.</li>
    <li><b>Sewa atau beli terus?</b> Sewa termasuk servis dan penapis sepanjang tempoh. Beli terus hanya termasuk servis 1 tahun.</li>
    <li><b>Mungkin pindah rumah?</b> Pelan 3+2 boleh dipulangkan selepas 3 tahun tanpa penalti. Baca <a href="cara-sewa.html" style="color:var(--blue);font-weight:600">Cara Sewa</a>.</li>
  </ul>
  <p>Mahu bandingkan dua atau tiga model sebelah-menyebelah? Guna <a href="bandingkan.html" style="color:var(--blue);font-weight:600">Bandingkan</a>, atau lihat <a href="penapis-air.html" style="color:var(--blue);font-weight:600">semua 12 penapis air</a>.</p>
""",
 [("Penapis air Coway mana paling murah?", f"Cinnamon, dari {price('cinnamon')} sebulan untuk pelan 7 tahun. Untuk model dengan air panas dan sejuk, NeoN bermula dari {price('neon')} sebulan."),
  ("Penapis air Coway mana paling sesuai untuk keluarga besar?", "Villaem III, dengan tangki 11.4L dan 6 tahap suhu panas. Untuk rumah yang sangat sibuk, model berdiri seperti Core Plus juga sesuai."),
  ("Lebih baik sewa atau beli penapis air?", "Sewa jika anda mahu servis dan penggantian penapis sepanjang tempoh tanpa kos tambahan. Beli terus jika anda mahu memiliki mesin dan sanggup membeli penapis sendiri selepas tahun pertama.")],
 "Hi, saya baca artikel penapis air terbaik 2026. Boleh cadangkan model?", others("blog-penapis-air-terbaik-2026.html"))


# ---------------------------------------------------------------- shared numbers (NeoN, from data.js)
K = M["neon"]["pkg"]
def tot(kind, plan):
    promo, months = {"7+0": (7, 84), "5+0": (5, 60), "3+2": (3, 36)}[plan]
    return promo * 20 + (months - promo) * K[kind][plan]
def r2(v): return "RM{:,.2f}".format(v).replace(".00", "")
def ph(plan): return r2(K["heart"][plan])
def ps(plan): return r2(K["self"][plan])

# ---------------------------------------------------------------- 4. Promosi RM20
page("blog-promosi-rm20.html",
 "Promosi RM20: <em>apa sebenarnya</em> anda bayar", 4, f"""
  <p><b>Jawapan ringkas:</b> RM20 sebulan ialah harga untuk <b>bulan-bulan pertama sahaja</b>: 7 bulan untuk pelan 7+0, 5 bulan untuk 5+0 dan 3 bulan untuk 3+2. Selepas itu anda bayar harga sewa biasa. Untuk NeoN dengan Heart Service, itu bermakna RM20 untuk 7 bulan, kemudian {ph('7+0')} sebulan.</p>

  <h2>Kiraan penuh: NeoN, Heart Service</h2>
  <div class="scroll-x"><table class="ctable">
    <tr><th>Pelan</th><th>Bulan RM20</th><th>Selepas itu</th><th>Jumlah keseluruhan</th></tr>
    <tr><td>7+0 (7 tahun)</td><td>7 bulan</td><td>{ph('7+0')} × 77 bulan</td><td><b>{r2(tot('heart','7+0'))}</b></td></tr>
    <tr><td>5+0 (5 tahun)</td><td>5 bulan</td><td>{ph('5+0')} × 55 bulan</td><td><b>{r2(tot('heart','5+0'))}</b></td></tr>
    <tr><td>3+2 (3 tahun wajib)</td><td>3 bulan</td><td>{ph('3+2')} × 33 bulan</td><td><b>{r2(tot('heart','3+2'))}</b> untuk 3 tahun</td></tr>
  </table></div>
  <p class="fine">Berdasarkan harga contoh di laman ini. Sahkan dengan sebut harga rasmi sebelum tempah.</p>

  <h2>Berapa anda jimat?</h2>
  <p>Tanpa promosi, 7 bulan pertama pelan 7+0 akan berharga {r2(7*K['heart']['7+0'])}. Dengan promosi, anda bayar RM140 sahaja. Itu penjimatan <b>{r2(7*K['heart']['7+0']-140)}</b>. Untuk pelan 5+0, penjimatannya {r2(5*K['heart']['5+0']-100)}.</p>

  <h2>Produk mana yang layak?</h2>
  <p>Menurut promosi semasa: penapis air, penapis udara, penapis luar dan washer dryer. Tilam, kerusi urut dan penghawa dingin pula mendapat rebat RM10 sebulan selama 20 bulan. Lihat butiran di halaman <a href="promosi.html" style="color:var(--blue);font-weight:600">Promosi</a>.</p>

  <h2>3 perkara yang perlu ditanya sebelum tempah</h2>
  <ul>
    <li><b>Ada yuran pendaftaran?</b> Coway biasanya mengenakan RM200, tetapi sesetengah promosi mengecualikannya.</li>
    <li><b>Bila promosi tamat?</b> Promosi bertukar setiap bulan. Tempahan perlu dihantar sebelum tarikh akhir.</li>
    <li><b>Penalti jika tamat awal?</b> Pelan 7+0 dan 5+0 ada penalti. Pelan 3+2 boleh dipulangkan selepas 3 tahun.</li>
  </ul>
""",
 [("Betul ke RM20 sebulan untuk 7 tahun?", f"Tidak. RM20 untuk 7 bulan pertama sahaja (pelan 7+0). Selepas itu harga biasa, contohnya {ph('7+0')} sebulan untuk NeoN dengan Heart Service."),
  ("Promosi RM20 untuk model apa?", "Penapis air, penapis udara, penapis luar dan washer dryer dalam promosi semasa. Senarai boleh berubah setiap bulan."),
  ("Berapa jumlah bayaran NeoN selama 7 tahun?", f"Kira-kira {r2(tot('heart','7+0'))} dengan Heart Service, termasuk servis dan penapis sepanjang tempoh, berdasarkan harga contoh.")],
 "Hi, saya nak tahu promosi RM20 bulan ini.", others("blog-promosi-rm20.html"))

# ---------------------------------------------------------------- 5. Heart vs Self Service
d7 = tot('heart','7+0') - tot('self','7+0')
page("blog-heart-vs-self-service.html",
 "Heart Service atau <em>Self Service?</em>", 4, f"""
  <p><b>Jawapan ringkas:</b> <b>Heart Service</b> bermaksud juruteknik Coway datang menukar penapis dan mencuci mesin. <b>Self Service</b> bermaksud penapis dihantar dan anda tukar sendiri. Untuk NeoN, beza harganya hanya <b>RM5 sebulan</b>, atau kira-kira {r2(d7)} sepanjang 7 tahun.</p>

  <h2>Beza harga: NeoN</h2>
  <div class="scroll-x"><table class="ctable">
    <tr><th>Pelan</th><th>Heart Service</th><th>Self Service</th><th>Beza sebulan</th></tr>
    <tr><td>7+0</td><td>{ph('7+0')}</td><td>{ps('7+0')}</td><td>{r2(K['heart']['7+0']-K['self']['7+0'])}</td></tr>
    <tr><td>5+0</td><td>{ph('5+0')}</td><td>{ps('5+0')}</td><td>{r2(K['heart']['5+0']-K['self']['5+0'])}</td></tr>
    <tr><td>3+2</td><td>{ph('3+2')}</td><td>{ps('3+2')}</td><td>{r2(K['heart']['3+2']-K['self']['3+2'])}</td></tr>
  </table></div>

  <h2>Apa yang anda dapat</h2>
  <div class="two" style="gap:20px;margin:8px 0 24px">
    <div style="padding:22px;border-radius:18px;background:var(--soft)"><b>Heart Service</b><ul style="margin-top:10px"><li>Juruteknik datang mengikut jadual</li><li>Penapis ditukar untuk anda</li><li>Mesin dicuci dan diperiksa</li><li>Masalah dikesan lebih awal</li></ul></div>
    <div style="padding:22px;border-radius:18px;background:var(--soft)"><b>Self Service</b><ul style="margin-top:10px"><li>Penapis baru dihantar ke rumah</li><li>Anda tukar sendiri, biasanya beberapa minit</li><li>Tiada temujanji, tiada orang masuk rumah</li><li>Bayaran bulanan lebih rendah</li></ul></div>
  </div>

  <h2>Mana satu untuk anda?</h2>
  <ul>
    <li><b>Pilih Heart Service</b> jika anda sibuk, ada warga emas di rumah, atau tidak mahu risau langsung tentang penyelenggaraan.</li>
    <li><b>Pilih Self Service</b> jika anda selesa melakukan kerja ringan, jarang ada di rumah pada waktu pejabat, atau mahu jimat setiap ringgit.</li>
  </ul>
  <p>Satu tip: RM5 sebulan untuk mesin yang dicuci oleh juruteknik biasanya berbaloi untuk keluarga dengan anak kecil. Jika anda ragu-ragu, mulakan dengan Heart Service.</p>
""",
 [("Apa beza Heart Service dan Self Service Coway?", "Heart Service: juruteknik datang tukar penapis dan cuci mesin. Self Service: penapis dihantar ke rumah dan anda tukar sendiri, dengan bayaran bulanan lebih rendah."),
  ("Berapa beza harga Heart Service dan Self Service?", f"Untuk NeoN pelan 7 tahun, {ph('7+0')} berbanding {ps('7+0')} sebulan, iaitu RM5 sebulan."),
  ("Susah ke tukar penapis sendiri?", "Tidak. Penapis Coway direka untuk ditukar dengan mudah, dan panduan disertakan. Jika anda tidak yakin, pilih Heart Service.")],
 "Hi, saya nak tahu beza Heart Service dan Self Service.", others("blog-heart-vs-self-service.html"))

# ---------------------------------------------------------------- 6. Air purifier by room size
page("blog-penapis-udara-saiz-bilik.html",
 "Pilih penapis udara <em>ikut saiz bilik</em>", 4, f"""
  <p><b>Jawapan ringkas:</b> ukur keluasan bilik dalam kaki persegi, kemudian pilih penapis yang liputannya <b>sama atau lebih besar</b>. Bilik tidur biasa cukup dengan model kecil. Ruang tamu terbuka memerlukan model seperti {link('suite')} (sehingga 990 kaki persegi).</p>

  <h2>Langkah 1: kira saiz bilik</h2>
  <p>Darab panjang dengan lebar dalam kaki. Contoh: bilik 12 kaki × 12 kaki = 144 kaki persegi. Jika anda tahu ukuran dalam meter, darab hasilnya dengan 10.76.</p>
  <div class="scroll-x"><table class="ctable">
    <tr><th>Ruang</th><th>Anggaran saiz</th></tr>
    <tr><td>Bilik tidur kecil</td><td>100 hingga 150 kaki persegi</td></tr>
    <tr><td>Bilik tidur utama</td><td>150 hingga 250 kaki persegi</td></tr>
    <tr><td>Ruang tamu kondominium</td><td>250 hingga 450 kaki persegi</td></tr>
    <tr><td>Ruang tamu + makan terbuka</td><td>450 kaki persegi ke atas</td></tr>
  </table></div>
  <p class="fine">Anggaran umum sahaja. Ukur ruang anda sendiri untuk keputusan tepat.</p>

  <h2>Langkah 2: padankan dengan model</h2>
  <div class="scroll-x"><table class="ctable">
    <tr><th>Model</th><th>Paling sesuai untuk</th><th>Sewa dari</th></tr>
    <tr><td>{link('studio')}</td><td>Bilik hingga 818 kaki persegi, 3 lapisan penapis</td><td>{price('studio')}/bulan</td></tr>
    <tr><td>{link('storm-2')}</td><td>Bilik tidur dan ruang sederhana, 4 lapisan penapis</td><td>{price('storm-2')}/bulan</td></tr>
    <tr><td>{link('lombok-3')}</td><td>Ruang keluarga, 6 lapisan dengan ioniser</td><td>{price('lombok-3')}/bulan</td></tr>
    <tr><td>{link('suite')}</td><td>Ruang tamu hingga 990 kaki persegi</td><td>{price('suite')}/bulan</td></tr>
    <tr><td>{link('noble-2')}</td><td>Ruang besar, reka bentuk premium</td><td>{price('noble-2')}/bulan</td></tr>
  </table></div>
  <p>Untuk liputan tepat Storm II, Lombok III dan Noble II, WhatsApp saya dengan saiz ruang anda.</p>

  <h2>Tip untuk musim jerebu</h2>
  <ul>
    <li>Tutup tingkap dan pintu bilik semasa penapis berjalan.</li>
    <li>Pilih saiz yang sedikit lebih besar daripada bilik. Udara dibersihkan lebih cepat.</li>
    <li>Letakkan penapis di tempat udara boleh mengalir, bukan di sudut tersorok.</li>
    <li>Satu penapis untuk satu ruang. Penapis di ruang tamu tidak akan membersihkan bilik tidur yang pintunya tertutup.</li>
  </ul>
""",
 [("Penapis udara Coway mana sesuai untuk bilik tidur?", f"Untuk bilik tidur biasa, model seperti Storm II (dari {price('storm-2')} sebulan) atau Studio (dari {price('studio')} sebulan) sudah mencukupi."),
  ("Penapis udara Coway mana sesuai untuk ruang tamu?", "Suite, dengan liputan sehingga 990 kaki persegi, atau Noble II untuk ruang yang lebih besar."),
  ("Penapis udara boleh tapis jerebu?", "Ya. Penapis udara Coway mempunyai beberapa lapisan penapis untuk menapis habuk halus, bau dan zarah jerebu. Tutup tingkap supaya ia berkesan.")],
 "Hi, saya nak pilih penapis udara. Saiz bilik saya ...", others("blog-penapis-udara-saiz-bilik.html"))

# ---------------------------------------------------------------- 7. Rental home: 3+2
page("blog-rumah-sewa-pelan-3-2.html",
 "Tinggal rumah sewa? <em>Pilih pelan 3+2.</em>", 4, f"""
  <p><b>Jawapan ringkas:</b> pelan <b>3+2</b> hanya mewajibkan 3 tahun. Selepas itu anda boleh pulangkan mesin <b>tanpa penalti</b>, atau teruskan 2 tahun lagi. Bayaran bulanan lebih tinggi, tetapi anda tidak terikat 7 tahun jika anda mungkin berpindah.</p>

  <h2>Bandingkan komitmen: NeoN, Heart Service</h2>
  <div class="scroll-x"><table class="ctable">
    <tr><th>Pelan</th><th>Wajib</th><th>Sebulan</th><th>Jumlah wajib</th><th>Tamat awal</th></tr>
    <tr><td>7+0</td><td>7 tahun</td><td>{ph('7+0')}</td><td>{r2(tot('heart','7+0'))}</td><td>Ada penalti</td></tr>
    <tr><td>5+0</td><td>5 tahun</td><td>{ph('5+0')}</td><td>{r2(tot('heart','5+0'))}</td><td>Ada penalti</td></tr>
    <tr><td>3+2</td><td>3 tahun</td><td>{ph('3+2')}</td><td><b>{r2(tot('heart','3+2'))}</b></td><td>Bebas selepas 3 tahun</td></tr>
  </table></div>
  <p class="fine">Jumlah termasuk bulan promosi RM20, berdasarkan harga contoh.</p>
  <p>Perhatikan: jumlah wajib pelan 3+2 adalah yang <b>paling rendah</b>, kerana tempohnya paling pendek. Anda bayar lebih setiap bulan, tetapi kurang secara keseluruhan jika anda memang akan berpindah dalam 3 tahun.</p>

  <h2>Bila 3+2 tidak sesuai</h2>
  <p>Jika anda pasti akan tinggal di rumah yang sama selama 7 tahun, pelan 7+0 lebih murah setiap bulan dan lebih jimat dalam jangka panjang.</p>

  <h2>Kalau saya berpindah sebelum 3 tahun?</h2>
  <p>Coway boleh memindahkan pemasangan ke alamat baharu anda di kawasan liputan. Caj mungkin dikenakan. Jadi berpindah rumah tidak semestinya bermakna anda perlu menamatkan kontrak.</p>

  <h2>Tip untuk penyewa rumah</h2>
  <ul>
    <li>Tanya tuan rumah sebelum memasang. Pemasangan penapis air biasanya hanya melibatkan sambungan kecil pada paip sinki.</li>
    <li>Pilih model atas meja yang kecil seperti {link('neon')} supaya mudah dipindahkan.</li>
    <li>Simpan salinan kontrak dan tarikh mula, supaya anda tahu bila tempoh wajib 3 tahun tamat.</li>
  </ul>
""",
 [("Apa maksud pelan 3+2 Coway?", "Anda wajib menyewa selama 3 tahun. Selepas itu anda boleh pulangkan mesin tanpa penalti, atau teruskan 2 tahun lagi."),
  ("Penyewa rumah boleh sewa Coway?", "Boleh. Pastikan tuan rumah setuju dengan pemasangan, dan pertimbangkan pelan 3+2 jika anda mungkin berpindah."),
  ("Boleh pindahkan Coway ke rumah baru?", "Boleh. Coway boleh memindahkan pemasangan ke alamat baharu dalam kawasan liputan. Caj mungkin dikenakan.")],
 "Hi, saya tinggal rumah sewa dan berminat pelan 3+2.", others("blog-rumah-sewa-pelan-3-2.html"))

print("OK: 7 articles written")
