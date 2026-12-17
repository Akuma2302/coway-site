(function(){
const S = window.SITE, P = window.PRODUCTS;
const A = S.agent;
const ph = t => /^\[.*\]$/.test(t) ? `<span class="ph">${t}</span>` : t;
const money = v => (typeof v === "number") ? (Number.isInteger(v) ? "RM" + v.toLocaleString("en-MY") : "RM" + v.toFixed(2)) : v;
const wa = text => `https://wa.me/${A.phone}?text=${encodeURIComponent(text)}`;
window.waLink = wa;

const I = {
  wa:'<svg class="ico" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.4.6-.4.4c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.7-.1l1.9.9c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg>',
  truck:'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M1 3h15v13H1z"/><path d="M16 8h4l3 3v5h-7"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/></svg>',
  shield:'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
  wrench:'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/></svg>',
  badge:'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="6"/><path d="M8.2 13.4 7 22l5-3 5 3-1.2-8.6"/></svg>',
  drop:'<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.7s7 7.3 7 12.3a7 7 0 0 1-14 0c0-5 7-12.3 7-12.3z"/></svg>',
  wind:'<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9.6 4.6A2 2 0 1 1 11 8H2"/><path d="M12.6 19.4A2 2 0 1 0 14 16H2"/><path d="M17.7 7.7A2.5 2.5 0 1 1 19.5 12H2"/></svg>',
  bed:'<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 4v16M2 8h18a2 2 0 0 1 2 2v10M2 17h20"/><path d="M6 8v9"/></svg>',
  swap:'<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m17 2 4 4-4 4"/><path d="M3 11v-1a4 4 0 0 1 4-4h14"/><path d="m7 22-4-4 4-4"/><path d="M21 13v1a4 4 0 0 1-4 4H3"/></svg>',
  phone:'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
  clock:'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
  pin:'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
  check:'<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>'
};
window.ICONS = I;

/* ---------- product renders (SVG, soft-lit) ---------- */
let UID = 0;
function art(p, color, h){
  h = h || 150;
  // real photo: per-colour photo (p.cimg, keyed by swatch hex) first, then the main photo
  // a colour with no photo of its own falls back to the drawing, so the picture always matches the swatch
  const src = (color && p.cimg) ? p.cimg[color] : p.img;
  if (src) return `<img src="${src}" alt="Coway ${p.name}" style="height:${h}px;width:auto;max-width:100%;object-fit:contain" loading="lazy">`;
  const c = color || (p.colors && p.colors[0][1]) || "#e8edf3";
  const u = "a" + (++UID), t = p.type;
  const defs = `<defs>
    <linearGradient id="${u}s" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".22" stop-color="#fff" stop-opacity=".12"/><stop offset=".6" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".2"/></linearGradient>
    <linearGradient id="${u}v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".45"/><stop offset=".18" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".1"/></linearGradient>
    <linearGradient id="${u}g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2c3438"/><stop offset=".5" stop-color="#121719"/><stop offset="1" stop-color="#1d2427"/></linearGradient>
    <linearGradient id="${u}w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfe9ec" stop-opacity=".95"/><stop offset="1" stop-color="#bfe9ec" stop-opacity="0"/></linearGradient>
    <radialGradient id="${u}d" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#4a5d64"/><stop offset=".6" stop-color="#162125"/><stop offset="1" stop-color="#0b1113"/></radialGradient>
    <filter id="${u}b" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
    <filter id="${u}l" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="1.6"/></filter>
    <pattern id="${u}p" width="7" height="7" patternUnits="userSpaceOnUse"><circle cx="3.5" cy="3.5" r="1.25" fill="#000" fill-opacity=".16"/></pattern>
  </defs>`;
  const shadow = (cx, cy, rx) => `<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${rx*.11}" fill="#000" opacity=".22" filter="url(#${u}b)"/>`;
  const shade = (x,y,w,hh,r) => `<rect x="${x}" y="${y}" width="${w}" height="${hh}" rx="${r}" fill="url(#${u}s)"/><rect x="${x}" y="${y}" width="${w}" height="${hh}" rx="${r}" fill="url(#${u}v)"/>`;
  const svg = (vb, inner, scale) => `<svg height="${Math.round(h*(scale||1))}" viewBox="${vb}" role="img" aria-label="Coway ${p.name}">${defs}${inner}</svg>`;
  const leds = (x,y,w) => `<rect x="${x}" y="${y}" width="${w}" height="40" rx="10" fill="url(#${u}g)"/><rect x="${x+2}" y="${y+2}" width="${w-4}" height="14" rx="7" fill="#fff" opacity=".06"/>
    <circle cx="${x+w*.25}" cy="${y+18}" r="3.4" fill="#8fe3e6" filter="url(#${u}l)"/><circle cx="${x+w*.25}" cy="${y+18}" r="2.2" fill="#d9fbfc"/>
    <circle cx="${x+w*.5}" cy="${y+18}" r="3.4" fill="#ff7a66" filter="url(#${u}l)"/><circle cx="${x+w*.5}" cy="${y+18}" r="2.2" fill="#ffd2c9"/>
    <circle cx="${x+w*.75}" cy="${y+18}" r="2.2" fill="#e9eef0" opacity=".8"/>
    <rect x="${x+w*.18}" y="${y+28}" width="${w*.14}" height="2" rx="1" fill="#fff" opacity=".35"/><rect x="${x+w*.43}" y="${y+28}" width="${w*.14}" height="2" rx="1" fill="#fff" opacity=".35"/><rect x="${x+w*.68}" y="${y+28}" width="${w*.14}" height="2" rx="1" fill="#fff" opacity=".35"/>`;
  const tap = (cx, y, len) => `<rect x="${cx-26}" y="${y-6}" width="52" height="${len+34}" rx="14" fill="#000" opacity=".07"/>
    <rect x="${cx-9}" y="${y}" width="18" height="15" rx="5" fill="#252b2e"/><rect x="${cx-5}" y="${y+12}" width="10" height="5" rx="2" fill="#3a4246"/>
    <rect x="${cx-1.6}" y="${y+17}" width="3.2" height="${len}" rx="1.6" fill="url(#${u}w)"/>`;
  const tray = (cx, y, w) => `<rect x="${cx-w/2}" y="${y}" width="${w}" height="13" rx="6.5" fill="#262c2f"/>${[...Array(7)].map((_,i)=>`<rect x="${cx-w/2+10+i*(w-20)/7}" y="${y+4}" width="${(w-20)/7-4}" height="5" rx="2.5" fill="#3d4549"/>`).join("")}`;

  if (p.cat === "udara") return svg("0 0 200 360", `${shadow(100,346,66)}
    <rect x="42" y="14" width="116" height="326" rx="44" fill="${c}"/>${shade(42,14,116,326,44)}
    <rect x="58" y="28" width="84" height="44" rx="18" fill="url(#${u}g)"/>${[...Array(6)].map((_,i)=>`<rect x="66" y="${35+i*5.6}" width="68" height="2" rx="1" fill="#fff" opacity=".08"/>`).join("")}
    <circle cx="100" cy="112" r="15" fill="none" stroke="#8fe3e6" stroke-width="3" filter="url(#${u}l)"/><circle cx="100" cy="112" r="15" fill="none" stroke="#d9fbfc" stroke-width="1.4"/>
    <rect x="62" y="150" width="76" height="170" rx="26" fill="url(#${u}p)"/>
    <rect x="44" y="40" width="3" height="270" rx="1.5" fill="#fff" opacity=".4"/>`, 1);
  if (t === "Tilam") return svg("0 0 320 190", `${shadow(160,170,150)}
    <path d="M44 52 H276 L306 98 H14 Z" fill="${c}"/><path d="M44 52 H276 L306 98 H14 Z" fill="#fff" opacity=".35"/>
    ${[...Array(5)].map((_,i)=>`<path d="M${70+i*45} 56 L${50+i*55} 94" stroke="#000" stroke-opacity=".07" stroke-width="1.5"/>`).join("")}
    <path d="M30 70 H290" stroke="#000" stroke-opacity=".05" stroke-width="1.5"/>
    <rect x="14" y="98" width="292" height="58" rx="6" fill="${c}"/><rect x="14" y="98" width="292" height="58" rx="6" fill="url(#${u}v)"/>
    <rect x="14" y="98" width="292" height="5" fill="#fff" opacity=".5"/><rect x="14" y="148" width="292" height="3" fill="#000" opacity=".08"/>
    <rect x="22" y="156" width="10" height="12" rx="2" fill="#3a3f42"/><rect x="288" y="156" width="10" height="12" rx="2" fill="#3a3f42"/>`, .62);
  if (t === "Kerusi urut") return svg("0 0 240 300", `${shadow(120,286,100)}
    <path d="M70 20 Q70 6 86 6 H150 Q168 6 168 22 L176 150 H62 Z" fill="${c}"/><path d="M70 20 Q70 6 86 6 H150 Q168 6 168 22 L176 150 H62 Z" fill="url(#${u}s)"/>
    <rect x="88" y="24" width="62" height="96" rx="20" fill="#000" opacity=".08"/>
    <rect x="34" y="126" width="172" height="46" rx="20" fill="${c}"/><rect x="34" y="126" width="172" height="46" rx="20" fill="url(#${u}v)"/>
    <rect x="22" y="104" width="40" height="80" rx="18" fill="${c}"/><rect x="22" y="104" width="40" height="80" rx="18" fill="url(#${u}s)"/>
    <rect x="178" y="104" width="40" height="80" rx="18" fill="${c}"/><rect x="178" y="104" width="40" height="80" rx="18" fill="url(#${u}s)"/>
    <path d="M80 172 L64 272 H108 L120 172 Z" fill="${c}"/><path d="M80 172 L64 272 H108 L120 172 Z" fill="#000" opacity=".12"/>
    <rect x="190" y="118" width="16" height="10" rx="3" fill="url(#${u}g)"/>`, 1);
  if (t === "Aircond") return svg("0 0 320 130", `${shadow(160,120,140)}
    <rect x="10" y="14" width="300" height="84" rx="24" fill="${c}"/>${shade(10,14,300,84,24)}
    <rect x="34" y="78" width="252" height="10" rx="5" fill="#262c2f" opacity=".85"/>${[...Array(12)].map((_,i)=>`<rect x="${44+i*20}" y="80" width="2" height="6" fill="#fff" opacity=".12"/>`).join("")}
    <circle cx="276" cy="36" r="3" fill="#8fe3e6" filter="url(#${u}l)"/><circle cx="276" cy="36" r="1.8" fill="#d9fbfc"/>`, .45);
  if (t === "Mesin basuh") return svg("0 0 200 270", `${shadow(100,258,86)}
    <rect x="18" y="8" width="164" height="244" rx="16" fill="${c}"/>${shade(18,8,164,244,16)}
    <rect x="30" y="20" width="140" height="30" rx="10" fill="url(#${u}g)"/><circle cx="148" cy="35" r="8" fill="#3a4246"/><circle cx="148" cy="35" r="3" fill="#8fe3e6"/>
    <circle cx="100" cy="146" r="66" fill="#dfe3e5"/><circle cx="100" cy="146" r="66" fill="url(#${u}s)"/>
    <circle cx="100" cy="146" r="52" fill="url(#${u}d)"/><path d="M66 120 A44 44 0 0 1 110 104" stroke="#fff" stroke-opacity=".35" stroke-width="5" fill="none" stroke-linecap="round"/>`, 1);
  if (t === "Penapis luar") return svg("0 0 160 320", `${shadow(80,306,58)}
    <rect x="0" y="40" width="160" height="16" rx="6" fill="#9aa6ad"/><rect x="0" y="40" width="160" height="16" rx="6" fill="url(#${u}v)"/>
    <rect x="26" y="22" width="108" height="42" rx="10" fill="#2a3135"/><rect x="26" y="22" width="108" height="14" rx="7" fill="#fff" opacity=".08"/>
    <rect x="34" y="64" width="92" height="236" rx="40" fill="${c}"/>${shade(34,64,92,236,40)}
    <rect x="34" y="118" width="92" height="3" fill="#000" opacity=".06"/>`, 1);
  if (t === "Bidet") return svg("0 0 260 200", `${shadow(130,186,110)}
    <rect x="62" y="10" width="136" height="60" rx="26" fill="${c}"/><rect x="62" y="10" width="136" height="60" rx="26" fill="url(#${u}v)"/>
    <ellipse cx="130" cy="114" rx="104" ry="68" fill="${c}"/><ellipse cx="130" cy="114" rx="104" ry="68" fill="url(#${u}s)"/>
    <ellipse cx="130" cy="120" rx="64" ry="40" fill="#cfd5d8"/><ellipse cx="130" cy="122" rx="56" ry="33" fill="#e8edef"/>
    <rect x="214" y="70" width="34" height="56" rx="12" fill="url(#${u}g)"/><circle cx="231" cy="88" r="3" fill="#8fe3e6"/>`, .8);
  if (t === "Berdiri") return svg("0 0 200 440", `${shadow(100,428,74)}
    <rect x="40" y="10" width="120" height="410" rx="22" fill="${c}"/>${shade(40,10,120,410,22)}
    ${leds(54,26,92)}${tap(100,104,96)}${tray(100,232,96)}
    <rect x="52" y="270" width="96" height="1.5" fill="#000" opacity=".08"/><rect x="138" y="300" width="4" height="40" rx="2" fill="#000" opacity=".12"/>
    ${[...Array(4)].map((_,i)=>`<rect x="72" y="${388+i*6}" width="56" height="2" rx="1" fill="#000" opacity=".1"/>`).join("")}
    <rect x="42" y="24" width="3" height="380" rx="1.5" fill="#fff" opacity=".45"/>`, 1);
  return svg("0 0 200 330", `${shadow(100,316,74)}
    <rect x="38" y="12" width="124" height="296" rx="24" fill="${c}"/>${shade(38,12,124,296,24)}
    ${leds(52,28,96)}${tap(100,110,104)}${tray(100,248,100)}
    <rect x="40" y="26" width="3" height="268" rx="1.5" fill="#fff" opacity=".45"/>`, 1);
}
window.productArt = art;

/* ---------- header / footer ---------- */
const NAV = [["penapis-air.html","Penapis Air"],["penapis-udara.html","Penapis Udara"],["produk-lain.html","Produk Lain"],["promosi.html","Promosi"],["cara-sewa.html","Cara Sewa"],["blog.html","Jurnal"],["hubungi.html","Hubungi"]];
const here = (location.pathname.split("/").pop() || "index.html");
const active = document.body.dataset.nav || here;
if (document.querySelector("body > .hero, body > .phero")) document.body.classList.add("dark-top");

document.body.insertAdjacentHTML("afterbegin", `
<div class="topbar"><div class="wrap">
  <div>Health Planner Coway Sah · <b>${ph(A.name)}</b> · ID ${ph(A.id)}</div>
  <div><span class="hide-sm">${ph(A.area)} · ${A.hours} · </span><b>BM</b> / EN</div>
</div></div>
<header class="hdr" id="hdr"><div class="wrap">
  <a class="brand" href="index.html"><span class="mark">c</span><span>${ph(A.name)}<small>Coway Health Planner</small></span></a>
  <nav class="menu" id="menu">${NAV.map(([h,t])=>`<a href="${h}" class="${h===active?"on":""}">${t}</a>`).join("")}</nav>
  <div class="hdr-cta"><a class="btn btn-wa btn-sm" href="${wa("Hi, saya nak tahu promosi Coway terkini.")}">${I.wa}WhatsApp</a>
  <button class="burger" aria-label="Menu" onclick="document.getElementById('menu').classList.toggle('open');document.body.classList.toggle('menu-open')"><span></span><span></span><span></span></button></div>
</div></header>
<div class="draft">DRAF · teks <span class="ph">berlatar kuning</span> perlu diganti · harga contoh</div>`);

document.body.insertAdjacentHTML("beforeend", `
<footer class="ftr"><div class="wrap">
  <div class="ftr-cta"><h2>Mulakan dengan <em>satu mesej.</em></h2>
    <div class="row"><a class="btn btn-wa" href="${wa("Hi, saya nak tanya tentang produk Coway.")}">${I.wa}WhatsApp saya</a><a class="btn btn-ghost" href="pilih.html">Bantu saya pilih</a></div></div>
  <div class="cols">
    <div><div class="brand"><span class="mark">c</span><span>${ph(A.name)}<small>Coway Health Planner</small></span></div>
      <p>Health Planner Coway sah (ID ${ph(A.id)}). Saya bantu anda pilih pakej yang betul dan uruskan tempahan hingga pemasangan.</p></div>
    <div><h4>Produk</h4><a href="penapis-air.html">Penapis Air</a><a href="penapis-udara.html">Penapis Udara</a><a href="produk-lain.html">Tilam &amp; Kerusi Urut</a><a href="produk-lain.html">Aircond &amp; Dobi</a><a href="bandingkan.html">Bandingkan model</a></div>
    <div><h4>Panduan</h4><a href="pilih.html">Bantu Saya Pilih</a><a href="cara-sewa.html">Cara Sewa</a><a href="promosi.html">Promosi</a><a href="trade-in.html">Trade-in</a><a href="faq.html">Soalan Lazim</a><a href="blog.html">Jurnal</a></div>
    <div><h4>Hubungi</h4><a href="${wa("Hi")}">WhatsApp ${ph(A.phoneShow)}</a><a href="hubungi.html">${A.hours}</a><a href="tentang.html">Tentang Saya</a></div>
  </div>
  <div class="legal">Laman ini dikendalikan secara bebas oleh Health Planner Coway yang sah dan <b>bukan</b> laman rasmi Coway (Malaysia) Sdn. Bhd. Semua tempahan diproses melalui sistem rasmi Coway. Harga termasuk SST dan boleh berubah tanpa notis. T&amp;S terpakai. Dikemas kini: ${ph(S.updated)}. Foto gaya hidup: Unsplash.<br><a href="privasi.html" style="display:inline">Notis Privasi (PDPA)</a> · <a href="privasi.html" style="display:inline">Terma &amp; Syarat</a> · © 2026</div>
  <div class="mega" aria-hidden="true">Air bersih.</div>
</div></footer>
<a class="btn btn-wa fab" id="fab" href="${wa("Hi, saya nak tanya tentang produk Coway.")}">${I.wa}WhatsApp</a>`);

/* ---------- compare (kept per visitor in browser storage) ---------- */
const CMP_KEY = "cmp", CMP_MAX = 3;
const cmpGet = () => { try { return JSON.parse(localStorage.getItem(CMP_KEY) || "[]"); } catch(e) { return window.__cmp || []; } };
const cmpSet = v => { window.__cmp = v; try { localStorage.setItem(CMP_KEY, JSON.stringify(v)); } catch(e) {} };
window.cmpToggle = (slug, box) => {
  let v = cmpGet();
  if (v.includes(slug)) v = v.filter(s => s !== slug);
  else if (v.length >= CMP_MAX) { box.checked = false; alert("Anda boleh bandingkan sehingga " + CMP_MAX + " model."); return; }
  else v.push(slug);
  cmpSet(v); drawCmpBar();
};
function drawCmpBar(){
  const v = cmpGet(); let bar = document.getElementById("cmpbar");
  if (!bar) { bar = document.createElement("div"); bar.id = "cmpbar"; bar.className = "cmpbar"; document.body.appendChild(bar); }
  if (!v.length || /bandingkan\.html$/.test(location.pathname)) { bar.classList.remove("show"); return; }
  const items = v.map(s => P.find(p => p.slug === s)).filter(Boolean);
  bar.innerHTML = `<div class="cmp-items">${items.map(p=>`<span class="cmp-item">${art(p,null,34)}${p.name}<button onclick="cmpRemove('${p.slug}')" aria-label="Buang">×</button></span>`).join("")}</div>
    <a class="btn btn-blue btn-sm" href="bandingkan.html" ${items.length<2?'aria-disabled="true" onclick="return false" style="opacity:.5"':""}>Bandingkan (${items.length})</a>`;
  bar.classList.add("show");
}
window.cmpRemove = s => { cmpSet(cmpGet().filter(x => x !== s)); document.querySelectorAll(`.cmp input[data-s="${s}"]`).forEach(b=>b.checked=false); drawCmpBar(); };
window.cmpList = () => cmpGet().map(s => P.find(p => p.slug === s)).filter(Boolean);

/* ---------- product cards ---------- */
const stars = r => `<span class="stars" style="--r:${r}">★★★★★</span>`;
window.card = p => `<div class="card">
  ${p.badge ? `<span class="badge ${p.badge==="BARU"?"new":""}">${p.badge}</span>` : ""}
  <label class="cmp" title="Bandingkan"><input type="checkbox" aria-label="Bandingkan ${p.name}" data-s="${p.slug}" ${cmpGet().includes(p.slug)?"checked":""} onchange="cmpToggle('${p.slug}',this)"><span>Bandingkan</span></label>
  <a class="card-link" href="produk-${p.slug}.html">
  <div class="pic">${art(p,null,260)}<span class="view">Lihat pakej</span></div>
  <div class="body"><h3>${p.name}</h3><div class="code">${p.code} · ${p.type}</div>
  ${p.rating?`<div class="rate">${stars(p.rating)} <b>${p.rating}</b> <span>(${p.reviews})</span></div>`:""}
  ${p.colors.length>1?`<div class="dots">${p.colors.map(c=>`<i style="background:${c[1]}"></i>`).join("")}</div>`:""}
  <div class="tags">${p.tags.slice(0,3).map(t=>`<span class="tag">${t}</span>`).join("")}</div>
  <div class="price">${p.from ? `dari <b>${money(p.from)}</b>/bulan` : `<b>Tanya harga</b>`}</div></div></a></div>`;

window.renderGrid = (el, list) => { el.innerHTML = list.map(card).join(""); };

/* tabbed product row (home page) */
window.renderTabs = (tabsEl, gridEl, tabs) => {
  tabsEl.innerHTML = tabs.map((t,i)=>`<button class="tab ${i?"":"on"}" data-i="${i}">${t[0]}</button>`).join("");
  const show = i => renderGrid(gridEl, P.filter(tabs[i][1]).slice(0,4));
  tabsEl.querySelectorAll(".tab").forEach(b => b.onclick = () => { tabsEl.querySelectorAll(".tab").forEach(x=>x.classList.remove("on")); b.classList.add("on"); show(+b.dataset.i); });
  show(0);
};

/* ---------- category page: round "shop by type" tiles ---------- */
const TILES = {
  air: [["Semua", p=>true, null], ["Atas meja", p=>p.type==="Atas meja", "neon"], ["Berdiri", p=>p.type==="Berdiri", "core-plus"],
        ["Ada ais", p=>p.tags.includes("Ais"), "ais"], ["Penapis RO", p=>p.tags.includes("RO"), "neo-plus"], ["Bawah RM60", p=>p.from && p.from<=60, "cinnamon"]],
  udara: [["Semua", p=>true, null], ["Bilik tidur", p=>p.suits.some(s=>/Bilik/.test(s)), "studio"], ["Ruang tamu / besar", p=>p.suits.some(s=>/tamu|besar|terbuka/i.test(s)), "atrium"], ["Bawah RM60", p=>p.from && p.from<=60, "storm-2"]],
  lain: null
};
window.renderCategory = (cat) => {
  const list = P.filter(p => p.cat === cat);
  const el = document.getElementById("list"), fl = document.getElementById("filters");
  let tiles = TILES[cat];
  if (!tiles) tiles = [["Semua", p=>true, null], ...[...new Set(list.map(p=>p.group))].map(g => [g, p=>p.group===g, list.find(p=>p.group===g).slug])];
  const draw = i => {
    const [label, fn] = tiles[i];
    const items = list.filter(fn);
    if (i === 0 && cat !== "udara") {
      const key = cat === "lain" ? "group" : "type";
      const groups = [...new Set(list.map(p=>p[key]))];
      el.innerHTML = groups.map(g=>`<h2 class="group-title">${g}</h2><div class="grid">${list.filter(p=>p[key]===g).map(card).join("")}</div>`).join("");
    } else el.innerHTML = `<h2 class="group-title">${i?label:"Semua model"} <span class="count">${items.length} model</span></h2><div class="grid">${items.map(card).join("")}</div>`;
  };
  fl.className = "rounds";
  fl.innerHTML = tiles.map(([label,,slug],i)=>{
    const p = slug && P.find(x=>x.slug===slug);
    return `<button class="round ${i?"":"on"}" data-i="${i}"><span class="circle">${p?art(p,null,70):`<b>${list.length}</b><small>model</small>`}</span><span class="rl">${label}</span></button>`;
  }).join("");
  fl.querySelectorAll(".round").forEach(b=>b.onclick=()=>{fl.querySelectorAll(".round").forEach(x=>x.classList.remove("on"));b.classList.add("on");draw(+b.dataset.i);});
  draw(0);
};

/* ---------- product page ---------- */
window.renderProduct = () => {
  const slug = document.body.dataset.slug || new URLSearchParams(location.search).get("m") || "neon";
  const p = P.find(x => x.slug === slug) || P[0];
  const catPage = {air:["penapis-air.html","Penapis Air"],udara:["penapis-udara.html","Penapis Udara"],lain:["produk-lain.html","Produk Lain"]}[p.cat];
  let colour = p.colors[0][0], pkgName = "", pkgVal = "";

  let priceHTML;
  if (p.pkg) {
    const rows = [["7+0","7 tahun","Paling jimat"],["5+0","5 tahun",""],["3+2","3+2 tahun","Boleh pulang selepas 3 thn"]];
    priceHTML = `<div class="label-sm">Pilih pakej <span>· klik satu untuk sediakan mesej WhatsApp</span></div>
    <table class="pkg-table"><tr><th></th><th>Heart Service<br><span style="font-weight:500">Juruteknik ke rumah</span></th><th>Self Service<br><span style="font-weight:500">Penapis dihantar</span></th></tr>
    ${rows.map(([k,l,s],i)=>`<tr><td class="rh">${l}<small>${s||k}</small></td>
      <td><button class="opt ${i===0?"on":""}" data-p="${l} Heart Service" data-v="${money(p.pkg.heart[k])}/bulan">${i===0?'<span class="best">PALING JIMAT</span>':""}<b>${money(p.pkg.heart[k])}</b><span>/bulan${p.promoMonths&&k!=="3+2"?` · RM20 × ${k[0]} bulan dulu`:p.promoMonths?" · RM20 × 3 bulan dulu":""}</span></button></td>
      <td><button class="opt" data-p="${l} Self Service" data-v="${money(p.pkg.self[k])}/bulan"><b>${money(p.pkg.self[k])}</b><span>/bulan</span></button></td></tr>`).join("")}
    <tr><td class="rh">Beli terus<small>Servis 1 tahun</small></td>
      <td><button class="opt" data-p="beli terus (Heart Service)" data-v="${money(p.pkg.outright.heart)}"><b>${money(p.pkg.outright.heart)}</b><span>sekali bayar</span></button></td>
      <td><button class="opt" data-p="beli terus (Self Service)" data-v="${money(p.pkg.outright.self)}"><b>${money(p.pkg.outright.self)}</b><span>sekali bayar</span></button></td></tr></table>`;
    pkgName = "7 tahun Heart Service"; pkgVal = money(p.pkg.heart["7+0"]) + "/bulan";
  } else {
    priceHTML = `<div class="simple-price"><div>Sewa bulanan dari<b>${p.from?money(p.from):"Tanya"}</b>${p.from?"/bulan, pelan 7 tahun":""}</div><div>Beli terus<b>${p.outright?money(p.outright):"Tanya"}</b>${p.outright?"sekali bayar":""}</div></div>
    <p class="fine">Pakej 5 tahun, 3+2 dan Self Service juga tersedia. Tanya di WhatsApp untuk jadual harga penuh.</p>`;
    pkgName = "sewa bulanan"; pkgVal = p.from ? "dari " + money(p.from) + "/bulan" : "";
  }

  // gallery thumbnails: one per colour, plus slots for real lifestyle photos
  const thumbs = p.colors.map(c => ({ html: art(p, c[1], 64), big: art(p, c[1], 300), c: c[0] }))
    .concat(["Di dapur","Pemasangan"].map(t => ({ html: `<span class="tph">${t}</span>`, big: `<div class="gph"><b>[Foto: ${t}]</b><span>Ganti dengan gambar sebenar</span></div>` })));
  const benefits = (p.benefits || p.features.map(f => f[0]).concat(["Servis & waranti termasuk", "Pemasangan percuma"])).slice(0, 5);
  const certs = p.cat === "air" ? ["Halal","TÜV","RoHS","WQA"] : p.cat === "udara" ? ["Halal","TÜV","RoHS"] : null;

  document.getElementById("pd").innerHTML = `
  <div class="gallery-wrap">
    <div class="gallery" id="gal">${art(p, p.colors[0][1], 300)}</div>
    <div class="thumbs">${thumbs.map((t,i)=>`<button class="thumb ${i?"":"on"}" data-i="${i}" aria-label="Gambar ${i+1}">${t.html}</button>`).join("")}</div>
  </div>
  <div>
    ${p.badge?`<span class="chip-promo">${p.badge}</span>`:""}
    <h1>Coway ${p.name}</h1><div class="code">${p.code} · ${p.type}</div>
    ${p.rating?`<div class="rate">${stars(p.rating)} <b>${p.rating}</b> <span>(${p.reviews} ulasan)</span></div>`:""}
    <p class="tagline">${p.tagline}</p>
    <ul class="benefits">${benefits.map(b=>`<li>${I.check}<span>${b}</span></li>`).join("")}</ul>
    ${certs?`<div class="certs">${certs.map(c=>`<span class="cert">${c}</span>`).join("")}<span class="ph" style="font-size:11px">[sahkan dengan Coway]</span></div>`:""}
    <label class="cmp cmp-inline"><input type="checkbox" aria-label="Bandingkan ${p.name}" data-s="${p.slug}" ${cmpGet().includes(p.slug)?"checked":""} onchange="cmpToggle('${p.slug}',this)"><span>Tambah untuk bandingkan</span></label>
    ${p.colors.length>1?`<div class="label-sm">Warna: <span id="cn">${colour}</span></div><div class="swatches">${p.colors.map((c,i)=>`<div class="sw ${i?"":"on"}" title="${c[0]}" data-c="${c[0]}" data-h="${c[1]}" style="background:${c[1]}"></div>`).join("")}</div>`:""}
    ${priceHTML}
    <div class="wa-preview"><small>Mesej WhatsApp anda:</small><span id="msg"></span></div>
    <a class="btn btn-wa btn-block" id="go" href="#">${I.wa}Hantar di WhatsApp</a>
    ${p.promoMonths?`<p class="fine">Promosi RM20 terpakai untuk bilangan bulan mengikut pelan (7+0: 7 bulan, 5+0: 5 bulan, 3+2: 3 bulan), kemudian kembali ke harga biasa. Pelan 5 & 7 tahun ada penalti jika ditamatkan awal.</p>`:""}
    <div class="includes">
      <div>${I.check}<span>Penghantaran & pemasangan percuma seluruh Malaysia</span></div>
      <div>${I.check}<span>Servis & waranti percuma sepanjang tempoh sewa</span></div>
      <div>${I.check}<span>Produk Coway tulen, diproses melalui sistem rasmi</span></div>
    </div>
  </div>`;

  document.getElementById("features").innerHTML = p.features.map(f=>`<div><h3>${f[0]}</h3><p>${f[1]}</p></div>`).join("");
  const how = document.getElementById("how");
  if (how && p.filters) {
    how.hidden = false;
    document.getElementById("howSteps").innerHTML = p.filters.map((f,i)=>`<div class="fstep"><span class="fnum">${i+1}</span><div><h3>${f[0]}</h3><div class="fcode">${f[1]}</div><p>${f[2]}</p></div></div>`).join("")
      + `<div class="fstep out"><span class="fnum">✓</span><div><h3>Air bersih ke gelas anda</h3><p>Panas, sejuk atau biasa, terus dari mesin.</p></div></div>`;
  }
  document.querySelectorAll(".thumb").forEach(b => b.onclick = () => {
    document.querySelectorAll(".thumb").forEach(x=>x.classList.remove("on")); b.classList.add("on");
    const t = thumbs[+b.dataset.i]; document.getElementById("gal").innerHTML = t.big;
    if (t.c) { colour = t.c; const cn = document.getElementById("cn"); if (cn) cn.textContent = colour;
      document.querySelectorAll(".sw").forEach(s=>s.classList.toggle("on", s.dataset.c===colour)); upd(); } });
  document.getElementById("specs").innerHTML = p.specs.map(s=>`<tr><td>${s[0]}</td><td>${s[1]}</td></tr>`).join("") + `<tr><td>Sesuai untuk</td><td>${p.suits.join(" · ")}</td></tr>`;
  const sim = P.filter(x => x.cat === p.cat && x.slug !== p.slug).slice(0, 4);
  document.getElementById("similar").innerHTML = sim.map(card).join("");

  const msg = document.getElementById("msg"), go = document.getElementById("go");
  const upd = () => { const t = `Hi, saya berminat Coway ${p.name}${p.colors.length>1?` (${colour})`:""}, pakej ${pkgName}${pkgVal?" "+pkgVal:""}. Boleh bantu?`; msg.textContent = t; go.href = wa(t); };
  document.querySelectorAll(".sw").forEach(s => s.onclick = () => {
    document.querySelectorAll(".sw").forEach(x=>x.classList.remove("on")); s.classList.add("on");
    colour = s.dataset.c; document.getElementById("cn").textContent = colour;
    document.querySelectorAll(".thumb").forEach((x,i)=>x.classList.toggle("on", thumbs[i].c===colour));
    document.getElementById("gal").innerHTML = art(p, s.dataset.h, 300); upd(); });
  document.querySelectorAll(".opt").forEach(o => o.onclick = () => {
    document.querySelectorAll(".opt").forEach(x=>x.classList.remove("on")); o.classList.add("on");
    pkgName = o.dataset.p; pkgVal = o.dataset.v; upd(); });
  upd();
};

/* ---------- picker ---------- */
window.initPicker = () => {
  const ans = { size:"s", need:"hot", space:"small" };
  const why = {
    "neon":"Kecil, cantik, panas & sejuk serta-merta. Sesuai untuk kondo dan keluarga kecil.",
    "neo-plus":"Penapis RO dengan tangki lebih besar untuk penggunaan air yang tinggi.",
    "villaem-3":"Tangki 11.4L dan 6 tahap suhu panas untuk keluarga besar.",
    "ais":"Penapis air yang boleh buat ais sendiri.",
    "cinnamon":"Pilihan paling jimat untuk air bersih biasa setiap hari.",
    "core-plus":"Model berdiri berkapasiti besar untuk keluarga besar atau pejabat."};
  const out = document.getElementById("result");
  const pick = () => {
    let k = "neon";
    if (ans.need==="ice") k="ais"; else if (ans.need==="cheap") k="cinnamon"; else if (ans.need==="ro") k="neo-plus";
    else if (ans.size==="l") k = ans.space==="ok" ? "core-plus" : "villaem-3";
    else if (ans.size==="m" && ans.space==="ok") k="villaem-3";
    const p = P.find(x=>x.slug===k);
    const t = `Hi, saya guna "Bantu Saya Pilih" dan dapat cadangan Coway ${p.name}. Boleh terangkan pakej?`;
    out.innerHTML = `<div class="eyebrow">Cadangan untuk anda</div>${art(p,null,220)}
      <h3>Coway ${p.name}</h3><p class="why">${why[k]}</p><p class="pp">dari <b>${money(p.from)}</b>/bulan</p>
      <div class="row"><a class="btn btn-wa" href="${wa(t)}">${I.wa}Tanya model ini</a><a class="btn btn-line" href="produk-${p.slug}.html">Lihat pakej</a></div>`;
  };
  document.querySelectorAll(".q").forEach(q => q.querySelectorAll(".chip").forEach(c => c.onclick = () => {
    q.querySelectorAll(".chip").forEach(x=>x.classList.remove("on")); c.classList.add("on"); ans[q.dataset.q] = c.dataset.v; pick(); }));
  pick();
};

/* fill [data-ph] placeholders and wa links on static pages */
document.querySelectorAll("[data-agent]").forEach(el => el.innerHTML = ph(A[el.dataset.agent]));
document.querySelectorAll("[data-wa]").forEach(el => el.href = wa(el.dataset.wa));
document.querySelectorAll("[data-icon]").forEach(el => el.innerHTML = I[el.dataset.icon]);
drawCmpBar();

/* =====================================================================
   MOTION ENGINE — intro, split text, reveals, parallax, pinned
   horizontal scroll, scroll-lit words, counters, cursor, magnetic
   buttons, page transitions. Respects prefers-reduced-motion.
   ===================================================================== */
const RM = matchMedia("(prefers-reduced-motion: reduce)").matches;
const FINE = matchMedia("(hover:hover) and (pointer:fine)").matches;
const body = document.body, hdr = document.getElementById("hdr"), fab = document.getElementById("fab");
let introDelay = 0;

/* intro (home only, once per visit) */
if (body.hasAttribute("data-intro") && !RM) {
  let seen = false; try { seen = sessionStorage.getItem("intro"); sessionStorage.setItem("intro","1"); } catch(e) {}
  if (!seen) {
    const d = document.createElement("div"); d.className = "intro";
    d.innerHTML = `<div class="t"><span>Air yang <em>lebih</em> baik.</span></div><div class="bar"><i></i></div>`;
    body.appendChild(d); document.documentElement.style.overflow = "hidden"; introDelay = 1500;
    setTimeout(() => { d.classList.add("out"); document.documentElement.style.overflow = ""; }, 1500);
    setTimeout(() => d.remove(), 2900);
  }
}

/* split headings into words */
function splitWords(el){
  let i = 0;
  const walk = node => [...node.childNodes].forEach(n => {
    if (n.nodeType === 3) {
      const frag = document.createDocumentFragment();
      n.textContent.split(/(\s+)/).forEach(part => {
        if (!part) return;
        if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(" ")); return; }
        const w = document.createElement("span"); w.className = "w";
        const s = document.createElement("span"); s.textContent = part; s.style.transitionDelay = (i++ * 0.07) + "s";
        w.appendChild(s); frag.appendChild(w);
      });
      n.replaceWith(frag);
    } else if (n.nodeType === 1 && n.tagName !== "BR" && !n.classList.contains("ph")) walk(n);
  });
  walk(el); el.classList.add("split");
}
document.querySelectorAll("[data-split], .phero h1, .hero h1").forEach(splitWords);

/* scroll-lit statement words */
const litWords = [];
document.querySelectorAll("[data-words]").forEach(el => {
  el.innerHTML = el.textContent.trim().split(/\s+/).map(w => `<span class="wd">${w}</span>`).join(" ");
  litWords.push(...el.querySelectorAll(".wd"));
});

/* reveal on view */
const RV_SEL = ".head,.card,.step,.feat>div,.why3>div,.fstep,.quote,.promo,.post,.faq details,.pstep,.stat,.tile,.agent,.contact-box,.spec,.q,.cat,.trust .t,.spot,.hs-head,.band,.ftr-cta,.ftr .cols>div,.round,.statement .sig,.lead,.result";
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { rootMargin: "0px 0px -8% 0px", threshold: .08 });
function scan(){
  if (RM) return;
  document.querySelectorAll(RV_SEL).forEach(el => {
    if (el.dataset.rv || el.closest(".hero,.phero,.cmpbar,.intro") ) return;
    el.dataset.rv = 1; el.classList.add("rv");
    const sib = [...el.parentElement.children].filter(x => x.dataset.rv); el.style.transitionDelay = (Math.min(sib.indexOf(el), 5) % 6) * 0.08 + "s";
    io.observe(el);
  });
  document.querySelectorAll(".reveal-img:not([data-rv]), .split:not([data-rv])").forEach(el => {
    el.dataset.rv = 1;
    if (el.closest(".hero,.phero")) { setTimeout(() => el.classList.add("in"), introDelay + 150); return; }
    io.observe(el);
  });
}
if (RM) document.querySelectorAll(".split,.reveal-img").forEach(e => e.classList.add("in"));
scan(); window.motionScan = scan;
new MutationObserver(() => { clearTimeout(scan.t); scan.t = setTimeout(scan, 30); }).observe(body, { childList: true, subtree: true });

/* counters */
const cio = new IntersectionObserver(es => es.forEach(e => {
  if (!e.isIntersecting) return; cio.unobserve(e.target);
  const el = e.target, to = parseFloat(el.dataset.count), t0 = performance.now(), dur = 1800;
  const step = now => { const k = Math.min(1, (now - t0) / dur), v = to * (1 - Math.pow(2, -10 * k)); el.textContent = (el.dataset.pre||"") + Math.round(k === 1 ? to : v) + (el.dataset.suf||""); if (k < 1) requestAnimationFrame(step); };
  RM ? (el.textContent = (el.dataset.pre||"") + to + (el.dataset.suf||"")) : requestAnimationFrame(step);
}), { threshold: .5 });
document.querySelectorAll("[data-count]").forEach(el => cio.observe(el));

/* horizontal pinned section */
const hs = document.querySelector(".hs"), track = hs && hs.querySelector(".hs-track"), bar = hs && hs.querySelector(".hs-progress i");
const hsOn = () => hs && matchMedia("(min-width:801px) and (min-height:621px)").matches && !RM;
function sizeHS(){ if (!hs) return; if (hsOn()) hs.style.height = (track.scrollWidth - innerWidth + innerHeight) + "px"; else { hs.style.height = ""; track.style.transform = ""; } }
addEventListener("resize", sizeHS); addEventListener("load", sizeHS); setTimeout(sizeHS, 300);

/* one scroll loop */
let lastY = scrollY, ticking = false;
const heroMedia = document.querySelector(".hero-media"), heroWrap = document.querySelector(".hero .wrap");
const pImgs = [...document.querySelectorAll(".reveal-img img, [data-parallax]")];
function frame(){
  ticking = false;
  const y = scrollY, vh = innerHeight;
  if (hdr && !body.classList.contains("menu-open")) {
    hdr.classList.toggle("scrolled", y > 40);
    hdr.classList.toggle("hide", y > 500 && y > lastY + 2);
    if (y < lastY - 2) hdr.classList.remove("hide");
  }
  if (fab) fab.classList.toggle("show", y > (document.querySelector(".hero") ? vh * .7 : 240));
  lastY = y;
  if (RM) return;
  if (heroMedia && y < vh * 1.2) { heroMedia.style.transform = `translate3d(0,${y * .35}px,0)`; heroWrap.style.opacity = Math.max(0, 1 - y / (vh * .7)); heroWrap.style.transform = `translate3d(0,${y * .15}px,0)`; }
  pImgs.forEach(img => { const r = img.parentElement.getBoundingClientRect(); if (r.bottom < 0 || r.top > vh) return; const s = parseFloat(img.dataset.parallax || .12); img.style.setProperty("--py", ((r.top + r.height / 2 - vh / 2) * -s).toFixed(1) + "px"); });
  litWords.forEach(w => w.classList.toggle("on", w.getBoundingClientRect().top < vh * .72));
  if (hsOn()) { const r = hs.getBoundingClientRect(), max = hs.offsetHeight - vh, k = Math.min(1, Math.max(0, -r.top / max)); track.style.transform = `translate3d(${-k * (track.scrollWidth - innerWidth)}px,0,0)`; if (bar) bar.style.width = (k * 100) + "%"; }
}
addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }, { passive: true });
frame();

/* custom cursor + magnetic buttons (desktop only) */
if (FINE && !RM) {
  const cur = document.createElement("div"); cur.className = "cursor"; body.appendChild(cur);
  let mx = -100, my = -100, cx = -100, cy = -100;
  addEventListener("mousemove", e => { mx = e.clientX; my = e.clientY; cur.classList.add("on"); });
  document.addEventListener("mouseleave", () => cur.classList.remove("on"));
  (function loop(){ cx += (mx - cx) * .2; cy += (my - cy) * .2; cur.style.transform = `translate3d(${cx}px,${cy}px,0)`; requestAnimationFrame(loop); })();
  document.addEventListener("mouseover", e => cur.classList.toggle("big", !!e.target.closest("a,button,.card,.tile,summary,label")));
  document.addEventListener("mousemove", e => {
    const b = e.target.closest(".btn:not(.fab)"); document.querySelectorAll(".btn.mag").forEach(x => { if (x !== b) { x.classList.remove("mag"); x.style.transform = ""; } });
    if (!b) return; const r = b.getBoundingClientRect(); b.classList.add("mag");
    b.style.transform = `translate(${(e.clientX - r.left - r.width / 2) * .22}px,${(e.clientY - r.top - r.height / 2) * .32}px)`;
  });
}

/* soft page transitions */
document.addEventListener("click", e => {
  const a = e.target.closest("a"); if (!a || RM || e.metaKey || e.ctrlKey || e.shiftKey || a.target) return;
  const href = a.getAttribute("href") || ""; if (!/\.html(\?|$)/.test(href) || href.startsWith("http")) return;
  e.preventDefault(); body.classList.add("leaving"); setTimeout(() => location.href = href, 320);
});
addEventListener("pageshow", () => body.classList.remove("leaving"));
document.querySelectorAll("#menu a").forEach(a => a.addEventListener("click", () => { document.getElementById("menu").classList.remove("open"); body.classList.remove("menu-open"); }));

})();
