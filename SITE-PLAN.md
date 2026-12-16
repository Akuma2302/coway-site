# Coway Agent Website — Plan

Based on a study of 5 live Coway sites (19 Nov 2026): emall.coway.com.my, ordercowaynow.com,
my-coway.com, cowaysalesteam.com, coway-new.com. The goal is to take the best idea from each
and fix what they get wrong.

---

## 1. Goal

Turn Google Ads and search traffic into **WhatsApp conversations that already know which
product and package the customer wants**, then close the sale through Coway's official system
(eMall agent link or your normal order process).

**Success measures**
- WhatsApp clicks and form submits per day (tracked as Google Ads conversions)
- Cost per lead from ads
- % of leads that arrive with a product and package already chosen

---

## 2. Positioning — what makes this site different

| Competitors do this | We do this instead |
|---|---|
| Shout "RM20/month" and hide the rest | **"RM20/month for your first 7 months, then RM59"** stated plainly. Honesty builds trust and cuts time-wasting chats. |
| Show one "from" price | Show the **full package grid** (5 yr / 7 yr × Heart Service / Self Service, plus outright) on every product page |
| 11 equal choices | A **"Which purifier fits me?"** 3-question picker that recommends one model |
| Generic "Contact us" | Every button opens WhatsApp with a **pre-filled message naming the product + package** |
| Faceless site | Your **name, photo, Health Planner ID, area**, plus a clear "independent authorised agent, not Coway's official site" note |
| English only | **Bahasa Melayu + English** at launch, Chinese later |

---

## 3. Site map

```
/                       Home
/promo                  Ad landing page (one hero product, e.g. NeoN) — no menu distractions
/promosi                Same landing page in BM
/promotions             This month's promos explained (RM20 rebate, RM10 rebate, trade-in RM1, office)
/water-purifier         Category: table top + floor standing, filter by need
/water-purifier/neon    Product page (one per model)
/air-purifier           Category (+ product pages)
/mattress, /massage-chair, /air-conditioner, /washer-dryer, /refrigerator, /outdoor-filter, /bidet
/pilih                  "Which purifier fits me?" picker
/how-rental-works       Plans explained: 3+2 vs 5+0 vs 7+0, Heart vs Self Service, penalties
/faq                    Real answers (minimum 12)
/blog                   Price-list and comparison articles (SEO)
/about                  You: name, photo, HP ID, area served, disclaimer
/contact                WhatsApp, phone, form, hours
/privacy                PDPA notice (required because the form collects personal data)
```

---

## 4. Page blueprints

### Home
1. Hero: "Air bersih untuk keluarga anda" + this month's promo in one honest line + WhatsApp button
2. Trust strip: free delivery & installation · 5–7 yr warranty · service every 2–4 months · your HP ID
3. "Most chosen" — 4 products with real monthly price
4. Picker teaser → /pilih
5. Category tiles (water, air, mattress, massage, aircond, laundry, fridge)
6. Trade-in banner (any brand, RM1 first month)
7. Short FAQ (5 questions) + "about your agent" card
8. Contact block

### /promo (Google Ads landing page)
Copy the ordercowaynow structure because it works, and fix its gaps:
problem list (boiling water, bottled water, child safety, small kitchen) → NeoN solution →
4 features → **package grid** → NeoN vs Neo Plus comparison → full FAQ → WhatsApp CTA.
No top menu, so visitors stay on the one offer.

### Product page (template, data-driven)
- Name, model code, colour swatches, photos
- **Package grid** (like my-coway.com):

  | | Heart Service | Self Service |
  |---|---|---|
  | 7 years (7+0) | RM59 | RM54 |
  | 5 years (5+0) | RM79 | RM74 |
  | 3+2 | RM106.92 | RM101.52 |
  | Outright | RM3,600 | RM3,500 |

  Each cell = a button → WhatsApp: *"Hi, saya berminat NeoN (Pink), pakej 7 tahun Heart Service RM59. Boleh bantu?"*
- Promo note: "RM20/month for the first 7 months on the 7+0 plan, then RM59" (only when active)
- Specs table, filters + replacement cycle, who it suits, compare with the closest model
- 3–5 product FAQs

### /pilih (picker)
3 questions → 1 recommendation + 1 alternative:
1. Household size (1–2 / 3–5 / 6+)
2. Need hot water? Ice? RO filtration?
3. Space and budget

Result card has a WhatsApp button that carries the answers in the message.

---

## 5. Content plan

**At launch (must have)**
- All product pages for water + air purifiers (~18), other categories as simple pages
- /how-rental-works, /faq (12+), /promotions, /about
- 4 blog posts: "Harga Coway 2026 (senarai penuh)", "Coway price list 2026",
  "NeoN vs Neo Plus", "RM20 promo: apa sebenarnya anda bayar"

**Monthly**
- Update prices and promos (one data file, see §6)
- 2 new blog posts (comparisons, area pages like "Coway agent Shah Alam")

---

## 6. Build

| Choice | Pick | Why |
|---|---|---|
| Framework | **Astro** (static site) | Fast pages (good for ads Quality Score), free to host, easy multi-language |
| Styling | Tailwind CSS | Quick, consistent |
| Product and price data | One `products.json` file | Change promos monthly in one place, every page updates |
| Hosting | Cloudflare Pages (free) | Malaysia-fast CDN, free SSL |
| Form | Sends to WhatsApp / email (Formspree or Cloudflare function) | No database to maintain |
| Domain | ~RM50/yr `.com` or `.my` | Avoid putting "coway" first in the name if Coway's agent rules forbid it (check) |

**Tracking**
- Google Tag Manager + GA4
- Google Ads conversions: WhatsApp click, phone click, form submit
- Record which product and package was clicked (so you know what sells)

**SEO basics** (most competitors skip these)
- Unique title + meta description per page with the model code ("Coway NeoN CHP-6210N Harga & Pakej 2026")
- Product + FAQ structured data
- BM/EN `hreflang`, sitemap, fast images (WebP)

---

## 7. Compliance checklist
- [ ] Disclaimer in footer and on /about: independent authorised Health Planner, not Coway (Malaysia) Sdn Bhd's official site
- [ ] Check Coway's internal rules on agent websites, logo use and domain names
- [ ] Prices marked "include SST, subject to change, T&C apply", with the date last updated
- [ ] PDPA privacy notice + consent tick box on the form
- [ ] Use only product photos and text you're allowed to use (Coway marketing kit)

---

## 8. Timeline

| Week | Work |
|---|---|
| 1 | Confirm details (§9), domain, gather photos and price list, write BM/EN copy for home + /promo |
| 2 | Build templates: home, /promo, category, product, package grid, WhatsApp links |
| 3 | Fill all products, picker, FAQ, rental guide, about, privacy |
| 4 | Tracking + Google Ads setup, test on phones, launch |
| After | 2 blog posts/month, update promos monthly, review which products get clicks |

---

## 9. Details needed from you
1. Name, Health Planner ID, area, photo to show on the site
2. WhatsApp number and contact hours
3. Should orders go through your **eMall agent link**, WhatsApp only, or both?
4. Which products to lead with (NeoN like the competitors, or something else?)
5. Languages: BM + EN at launch, add Chinese?
6. Domain name ideas
7. Your official current price list (all prices above came from competitor sites in Nov 2026 and must be checked)
