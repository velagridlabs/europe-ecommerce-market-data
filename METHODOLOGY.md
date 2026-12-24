# Methodology & Data Dictionary

This open repository publishes **CC BY 4.0 aggregate market statistics** derived from the **[EuroStoreIndex](https://eurostoreindex.com)** December 2026 European storefront snapshot.

## Scope & Quality Tiers

- **Geographic coverage:** 30 European e-commerce markets (`AT, BE, BG, CH, CY, CZ, DE, DK, EE, ES, FI, FR, GR, HR, HU, IE, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK, UK`).
- **Store classification:** Verified active online retail storefronts (`GOLD+`: **448,408 stores**; `PLATINUM` highest signal-density subset: **256,233 stores**). Non-retail websites, parked domains, and marketplaces are excluded.
- **GDPR posture:** This open repository contains **aggregate counts only** (zero store domains, zero contact details, zero personal data). Full commercial store-level exports at [eurostoreindex.com](https://eurostoreindex.com) are strictly corporate B2B role contacts only.

## Files

| File | Description |
|---|---|
| `data/europe_ecommerce_stats_2026_12.json` | Full machine-readable aggregate snapshot (also live at `https://eurostoreindex.com/api/stats.json`). |
| `data/countries.csv` | `country_code,country_name,gold_plus,platinum,eu_all` across all 30 European markets. |
| `data/platforms.csv` | `platform,gold_plus,platinum,eu_all` across major European e-commerce platforms. |
| `data/payments.csv` | `payment_method,gold_plus` for detected checkout payment gateways, wallets, and BNPL providers. |
| `data/shipping.csv` | `carrier,gold_plus` for detected European parcel carriers and locker networks. |

## Important Notes

- Counts reflect **detected storefront signals** at crawl time, not transaction volumes or merchant revenue.
- One store may offer multiple payment methods, shipping carriers, or marketing tools; therefore percentages across multi-valued facets need not sum to 100%.
- Full public methodology and legal notices: https://eurostoreindex.com/methodology
