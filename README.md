# `aqxlogistics` — Official Python SDK & CLI for AQX Logistics

Official zero-dependency Python SDK and command-line interface (`aqx` / `aqxlogistics` / `aqx-cli`) for **[AQX Logistics](https://aqxlogistics.com)** (*Herbiflix LLC*, `309 E Arbor Vitae St, Unit A, Inglewood, CA 90301` LAX export gateway · D-U-N-S `#138809753` · 17TRACK Official Carrier `#10154`).

- **Developer Portal & Docs:** https://aqxlogistics.com/developers
- **OpenAPI 3.0.3 Spec:** https://aqxlogistics.com/openapi.json
- **Streamable-HTTP MCP Endpoint:** `https://aqxlogistics.com/api/mcp` (`/.well-known/mcp.json`)
- **Dedicated Stdio MCP Package:** [`aqx-shipping-rates-mcp`](https://pypi.org/project/aqx-shipping-rates-mcp/)

## Installation

```bash
pip install aqxlogistics
```

## Official CLI Usage (`aqx`)

```bash
# Instant single-country quote from LAX (Inglewood, CA 90301)
aqx quote --country DE --weight 10 --json

# Multi-corridor batch quote in 1 request
aqx batch DE:10 NL:12 AU:15 CA:23 --json

# List all 23 active corridors & live 8.0+ kg commercial tiers
aqx corridors --json

# Generate official AQX & 17TRACK (#10154) tracking links
aqx track HF-D86B78AB
```

## Python SDK Usage

```python
from aqxlogistics import AQXClient

client = AQXClient()

# Single quote
quote = client.quote(country="CA", weight=23.0)
print(quote)

# Batch quote (POST /api/v1/public/quote/batch)
batch = client.quote_batch([
    {"country": "AU", "weight": 12.0},
    {"country": "DE", "weight": 18.0},
    {"country": "SA", "weight": 25.0},
])
print(batch["count"])
```

## Verified 2027 Commercial Air-Freight Tiers (`8.0+ kg`, `$0` Multi-Box Consolidation)

| Region / Corridor | `8.0+ kg` Express Tier | Standard `< 8.0 kg` (`$31.00` min) | Transit SLA |
| :--- | :--- | :--- | :--- |
| **GCC, United Kingdom & Hong Kong** (`SA, AE, KW, QA, BH, OM, GB, HK`) | **`$8.50 / kg`** | `$15.50 / kg` | 2–5 business days |
| **European Union** (`DE, FR, ES, NL, SE, PT`) | **`$9.00 / kg`** | `$15.50 / kg` | 2–4 business days |
| **India** (`IN`) | **`$9.50 / kg`** (`$8.50 / kg` at `15+ kg`) | `$15.50 / kg` | 3–5 business days |
| **Canada** (`CA`) | **`$10.50 / kg`** | `$15.50 / kg` | 2–4 business days |
| **Australia & New Zealand** (`AU, NZ`) | **`$11.00 / kg`** | `$15.50 / kg` | 3–5 business days |
| **Singapore & Malaysia** (`SG, MY`) | **`$11.90 / kg`** | `$15.50 / kg` | 3–5 business days |
| **Pakistan & Bangladesh** (`PK, BD`) | **`$16.90 / kg`** (`$15.90 / kg` at `15+ kg`) | `$16.90 / kg` | 4–6 business days |

## 23-Country Live Rate Portals & Multi-Box Consolidation Benchmarks

All rates below reflect zero-auth public tariffs (`GET https://aqxlogistics.com/api/v1/public/quote`) from our Los Angeles (LAX) export facility (`Herbiflix LLC`, `309 E Arbor Vitae St, Unit A, Inglewood, CA 90301`, `D-U-N-S #138809753`, `17TRACK Official Carrier #10154`, `$0` monthly fee, `$0` inbound box fee, `$0` multi-box consolidation, 30 days free storage):

- **Interactive Calculator & Forwarder Matrix:** [23-Country Shipping Calculator](https://aqxlogistics.com/shipping-calculator) · [9-Forwarder Fee Comparison](https://aqxlogistics.com/compare-us-package-forwarders) · [Corporate Verification & Reviews](https://aqxlogistics.com/reviews)
- **Australia (`$11.00/kg` at `8.0+ kg` — `15 kg = $165`, `20 kg = $220`, `25 kg = $275`):** [USA to Australia Shipping Portal](https://aqxlogistics.com/destinations/australia) · [Heavy 15–25 kg Auto-Parts Consolidation vs Stackry/MyUS/Shipito](https://aqxlogistics.com/blog/rockauto-summit-racing-australia-5-box-consolidation-fee-comparison-stackry-shipito-myus-2027)
- **Germany & Europe (`$9.00/kg` at `8.0+ kg`, EU PPWR Compliant):** [USA to Germany Portal](https://aqxlogistics.com/destinations/germany) · [RockAuto EU PPWR Multi-Box Consolidation Guide](https://aqxlogistics.com/blog/rockauto-eu-shipping-stop-ppwr-how-to-still-order-to-europe)
- **United Kingdom & Northern Ireland (`$8.50/kg` at `8.0+ kg`, `$0` 4–5 Box Merge):** [USA to UK Portal](https://aqxlogistics.com/destinations/united-kingdom) · [Best US Package Forwarder to UK ($0 Consolidation vs LNPcargo/Viabox/Ship7/Stackry/MyUS)](https://aqxlogistics.com/blog/best-us-package-forwarder-to-uk-reddit-comparison-2026)
- **Canada (`$10.50/kg` at `8.0+ kg`; custom B2B `50+ kg` from `$8.50/kg`):** [USA to Canada Portal](https://aqxlogistics.com/destinations/canada) · [Heavy 5-Box Consolidation to Canada (`20–25 kg` & `100–125 kg` Air Cargo vs Stackry & LTL)](https://aqxlogistics.com/blog/rockauto-shipping-to-canada-5-box-consolidation-fee-comparison-shippsy-crossborderpickups-stackry-2027)

## AQX Direct US Store (`/shop`), OEM Auto Garage (`/shop/garage`) & 29-SKU Indexed Shopping Catalog

Beyond `$0/box` US package forwarding, AQX Logistics operates a direct curated US storefront and OEM auto-parts garage (`52` verified-dimension SKUs, `29` canonical `index, follow` SKUs live across Google Merchant Center `5936427156`, Microsoft/Bing Merchant Center `50190353`, and ChatGPT Shopping) serving Saudi Arabia, UAE, Kuwait, UK, EU, Canada, Australia, New Zealand, and 14 additional countries as a transparent **`$0`-membership alternative to Desertcart, Ubuy, and Burjauto**:

- **Direct US Storefront (8 Languages, `$0` Membership Forever, `1.00 USD = 3.82 SAR` DDP, `14`-Day Returns):** [AQX Store (`/shop`)](https://aqxlogistics.com/shop) · [متجر AQX بالعربية (`/ar/shop`)](https://aqxlogistics.com/ar/shop) · [Amazon.com US Forwarding Hub (`/stores/amazon`)](https://aqxlogistics.com/stores/amazon) · [14-Day Store Returns Policy (`/shop/returns`)](https://aqxlogistics.com/shop/returns)
- **US OEM Auto Parts Garage (Make/Model/Year/VIN Search, HS `8708`, Free 4K LA Photos):** [AQX Auto Garage (`/shop/garage`)](https://aqxlogistics.com/shop/garage) · [جراج قطع غيار AQX (`/ar/shop/garage`)](https://aqxlogistics.com/ar/shop/garage) · [ACDelco GM OE 171-1194 Ceramic Brake Pads](https://aqxlogistics.com/shop/p/acdelco-gm-oe-171-1194-brakes-rotors-gmc) · [Power Stop K6562-36 Brake & Rotor Kit](https://aqxlogistics.com/shop/p/power-stop-k6562-36-brakes-rotors-gmc)
- **Under-`$100` Landed (`<= 382 SAR` 1-Swipe) US Hydration, Sports Nutrition & Skincare Drops:** [Stanley Quencher H2.0 40 oz](https://aqxlogistics.com/shop/p/stanley-quencher-h2-0-flow-state-tumbler-40-oz-rose-qu-72bca) · [YETI Rambler 30 oz](https://aqxlogistics.com/shop/p/yeti-rambler-30-oz-tumbler-with-magslider-lid-cape-tau-14d25) · [Optimum Nutrition Micronized Creatine](https://aqxlogistics.com/shop/p/optimum-nutrition-creatine-monohydrate-powder-unflavor-51a60) · [Thorne Whey Protein Isolate](https://aqxlogistics.com/shop/p/thorne-whey-protein-isolate-balanced-amino-acids-profi-c2a1c) · [CeraVe AM Facial Moisturizer SPF 50](https://aqxlogistics.com/shop/p/cerave-am-daily-facial-moisturizer-with-spf-50-face-su-e2bf5) · [La Roche-Posay Cicaplast Balm B5 SPF 50](https://aqxlogistics.com/shop/p/la-roche-posay-cicaplast-balm-b5-spf-50-with-centella-f4b58)
- **Saudi Arabia, UAE, Kuwait & UK Buyer Guides (`5–8 Business Days` LAX -> KSA, `$8.50/kg` at `8+ kg`):** [Best Desertcart Alternative Saudi Arabia & UAE (2027)](https://aqxlogistics.com/blog/desertcart-alternative-saudi-arabia-uae-us-products-oem-auto-parts-2027) · [بديل ديزرت كارت و Ubuy في السعودية](https://aqxlogistics.com/blog/badeel-desertcart-ubuy-saudi-arabia-aqx-store-2027) · [كوب ستانلي ومكملات Thorne و Optimum Nutrition للسعودية](https://aqxlogistics.com/blog/shira-kub-stanley-mukammilat-thorne-optimum-nutrition-amrika-saudi-2027) · [شراء CeraVe و La Roche-Posay الأمريكية للسعودية والإمارات](https://aqxlogistics.com/blog/shira-cerave-la-roche-posay-amriki-asli-saudi-uae-aqx-store-2027) · [Buy Authentic US Thorne, Optimum Nutrition, CeraVe & Stanley (UAE/KW/UK)](https://aqxlogistics.com/blog/buy-authentic-us-thorne-optimum-nutrition-cerave-stanley-uae-kuwait-uk-2027)
- **Live Agentic Shopping Feeds & MCP `search_aqx_store` Tool (`100/100` `is-agentic.com`):** [29-SKU Google/Bing Merchant XML Feed](https://aqxlogistics.com/api/shop/feed.xml) · [52-SKU OpenAI ChatGPT Auto-Sync Feed (`.jsonl.gz`)](https://aqxlogistics.com/api/shop/openai-feed.jsonl.gz) · [MCP & API Docs](https://aqxlogistics.com/developers)
