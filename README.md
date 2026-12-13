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
| **India** (`IN`) | **`$9.50 / kg`** (`$8.50 / kg` at `30+ kg`) | `$15.50 / kg` | 3–5 business days |
| **Canada** (`CA`) | **`$10.50 / kg`** | `$15.50 / kg` | 2–4 business days |
| **Australia & New Zealand** (`AU, NZ`) | **`$11.00 / kg`** | `$15.50 / kg` | 3–5 business days |
| **Singapore & Malaysia** (`SG, MY`) | **`$11.90 / kg`** | `$15.50 / kg` | 3–5 business days |
| **Pakistan & Bangladesh** (`PK, BD`) | **`$16.90 / kg`** (`$15.90 / kg` at `30+ kg`) | `$16.90 / kg` | 4–6 business days |
