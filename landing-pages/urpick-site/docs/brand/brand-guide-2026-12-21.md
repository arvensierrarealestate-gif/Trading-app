# Ur Pick brand guide (approved 21 Dec 2026)

Source: the owner's logo board (see logo-board-reference.png). The logo files in `assets/brand/` were rebuilt as vector from that board because no original artwork existed; the owner approved the rebuild on 21 Dec 2026.

## Name
"Ur Pick", two words, on everything written. Tagline: "It's your pick, always" (set in small caps on the logo). The domain stays urpick.shop and the welcome code stays `Urpick10off`.

## Colours
| Token | Hex | Use |
|---|---|---|
| Plum | #452B2F | monogram U, wordmark "Ur", buttons, badges, footer, dark bands |
| Plum deep | #2E1B1F | hover state |
| Peach | #FEC89A | monogram P, wordmark "Pick", light bands |
| Peach text | #C97A3E | peach-family accent that passes contrast on cream (links, highlight numbers, primary button on the landing page) |
| Cream | #FFF8F1 | page background |
| Peach tint | #FBE6D2 / #F5D4B6 | alternating sections, borders |
| Ink | #2B1A1E | body text |
| Taupe | #7E6A6E | secondary text |
| Tagline grey | #8A7F82 | tagline only |

## Type
Display: Bodoni Moda (Google Fonts), weights 400 and 500. Body and UI: Inter 400 to 600. Tagline: Inter 500, letter-spaced 0.2 em, uppercase.

## Files (`assets/brand/`)
- `urpick-logo-full.svg` monogram + wordmark + tagline (two-colour)
- `urpick-logo-mono.svg` monogram two-colour on white
- `urpick-logo-mono-plum.svg` monogram all plum (on peach)
- `urpick-logo-mono-peach.svg` monogram all peach (on plum)
- `urpick-logo-word.svg` wordmark with tagline
- `urpick-logo-word-notag.svg` wordmark alone (site header)
- `favicon.svg` plum rounded square with the peach monogram

## Packaging
Carton / mailer label, 4 × 6 in, two editions: `docs/brand/carton-label-xl-2026-12-21.pdf` (source `carton-label-xl.html`, needs the Bodoni Moda and Inter TTFs beside it to re-render). Cow Print on peach, Green Dino on plum. SKUs UP-CCC-XL-COW and UP-CCC-XL-DINO. Size line reads "supplier stated" until the sample is measured. No bleed or crop marks yet: add once the printer's spec is known.

## Site
The theme change (plum for sage, peach tints for sand, Bodoni Moda for Fraunces, logo in the header, "Ur Pick" wording) is in `index.src.html`, `landing/template.html` and `landing/cozy-cat-cave.json`, built by `tools/build.py`. Rules that still hold: no fabricated reviews, prices, stock or fit claims; the approved shipping and returns wording stays until ordering opens.

## Calm Collar tin label (digital mockup, 29 Dec 2026)
Round lid artwork for the Calm Collar, three editions (Plum, Grey, Cream), 1200 px: `calm-collar-tin-label-{plum,grey,cream}.png`, source `calm-collar-tin-label.html` (needs the Bodoni Moda TTFs beside it: BodoniModa-normal-400, normal-500, italic-400, from Google Fonts). Digital use only for now: it replaces the supplier's lid artwork in renders and listing images. It carries no claims: no "clinically proven", no day count, no ingredient, no neck size. The physical label, if ever printed, also needs the warning block and country of origin, and waits for the written supplier spec.

## Social avatars (29 Dec 2026)
`assets/brand/urpick-avatar-plum-on-cream-400.png` and `urpick-avatar-cream-on-plum-400.png`: 400 x 400 PNG exports of the plum monogram for TikTok, Instagram and Facebook profile photos. Plum on cream is the default; cream on plum is for dark app themes. Monogram sits inside a 56 px margin so it survives the circular crop. Rendered from `urpick-logo-mono-plum.svg`; no new artwork.

## Social handles (29 Dec 2026)
TikTok: @urpick.shop, https://www.tiktok.com/@urpick.shop. Business account, display name "Ur Pick", plum-on-cream avatar, website link to https://urpick.shop. Every caption and end card that names a handle uses @urpick.shop. Instagram and Facebook Page handles to be recorded when created; they should match.

## Calm Collar tin label: not in use (30 Dec 2026)
Owner's decision: no white labelling on the collar. The collar is sold in the supplier's own packaging. The three tin label editions above are kept as archived mockups only and must not appear on the site, in ads or in anything sent to the supplier. Ur Pick branding on the collar line is limited to the mailer or carton label, the product page and the ad end cards.
