# Cat Cave supplier specification (received 14 Dec 2026)

Source: the supplier's product details, forwarded by the owner, read against quotation **P-261029** (dated 29 Oct 2026, validity to 29 Nov 2026, now expired). Supplier contact details and unit costs stay out of this repository; they are on the quotation in the owner's files.

## What the supplier states

| Item | Supplier specification (Dec 2026) | Quotation P-261029 (Oct 2026) |
|---|---|---|
| Medium, external | 33 × 33 × 33 cm | 35 × 35 × 31 cm |
| Large, external | 36 × 36 × 36 cm | 43 × 40 × 35 cm |
| Extra Large, external | 40 × 40 × 40 cm | 48 × 45 × 38 cm |
| Openings (M / L / XL) | 18 × 12, 20 × 15, 24 × 21 cm | not stated |
| Pet-weight guidance (M / L / XL) | around 7, 12, 24 kg | not stated |
| Materials | short plush exterior over 2 cm sponge, PP cotton fill; bottom with thermoplastic non-slip particles, described as waterproof | sponge + PP foam + Oxford bottom |
| Contents | one removable cushion, no decorations | pictures show ears/horns, spikes and a hanging pom-pom |
| Care | cushion removable, machine or hand wash | not stated |
| Packaging | not stated | 1 pc per OPP bag |
| Lead time | not stated | about 15 days after payment |
| Quality control | two factory checks plus a photo check before shipment | not stated |

Supplier wording not published on the site because it cannot be verified from here: "windproof", "sound-insulating", "wear-resistant and anti-pilling".

## What went onto the site (14 Dec 2026)

- Size guide and `specs.external` now carry the specification's sizes, still marked supplier-stated and not independently verified.
- `specs.entrance` lists the three openings; `specs.weight` carries the pet-weight guidance labelled as guidance only; product weight stays pending.
- `specs.materials`, `specs.construction` and `specs.care` describe the plush-over-sponge shell, PP cotton fill, non-slip bottom, single removable cushion and washable cushion, each attributed to the supplier.
- FAQ fit, clean and shape answers rewritten to match. Usable interior stays "not yet measured".

## Open with the supplier before ordering

1. **One size chart.** The two documents disagree on every external size. Measure the sample (external L × W × H, interior floor and height, opening W × H) and ask the supplier which chart the order is made to.
2. **Decorations.** The specification says "no decorations"; the quotation pictures and the sample show ears, horns, spikes and a pom-pom. Confirm they are part of YY-001 and YY-002 at the quoted price.
3. **Product weight** per size, for shipping.
4. **Care label** wording for the shell.
5. **Material safety documentation** (test report or declaration for the fabrics and fill).
6. **Fresh quotation**, since P-261029 expired on 29 Nov 2026, and confirm the size each colour ships in.

## Shopify follow-up (needs an authenticated Shopify session)

Push the same values to product 10422837346523: `urpick.external_dimensions`, `interior_dimensions`, `entrance`, `weight`, `materials`, `construction`, `care`, `size_guide`, `sizes_note`, `fit_tip`, `whats_included`, `pending_items`; variant `size_cm` / `size_in` for the six variants; refresh the description drawers. `specs_confirmed` stays false until the size chart is settled.

## Sample read from the photos (14 Dec 2026)

Proportions off the frontal photo (fractions of the outer width): height ≈ 1.0–1.1, opening ≈ 0.75 wide and ≈ 0.70 of the height, rim tube ≈ 0.12, floor ≈ 0.75. The December spec's openings (0.55–0.60 wide, 0.36–0.53 tall) do not describe this sample; the quotation gives no openings. Using the curled adult Bengal as the only scale, the sample is roughly 38–45 cm wide outside with a floor of 30–35 cm: not a Medium on either chart, consistent with Large or Extra Large on both. Estimates only; nothing from them is published. Build: rim tube firm (keep); shell thin, roof dips and side wall bows when empty; lining thin and pale; cushion a flat pad; pom-pom on a string; bottom not photographed. Factory asks, the nine-number measuring plan and the supplier message are in the deep-dive page (claude.ai artifact "Cat Cave sample read").

## Sample order invoice (Alibaba, 12 Nov 2026)

Two units of the listing "Luxury Eco-Friendly Semi-Closed Warm Soft Four Seasons Universal Cat Cave House Indoor Pet Bed for Cats Dogs & Kittens" at $4.66 and $5.91 before tax, sample shipping $9.63 and $12.22 respectively, Maryland sales tax 6 percent on the goods, $34.65 paid. The two unit prices sit about 7 to 8 percent under the quotation's 10–100 tier for Medium ($5.00) and Large ($6.46), and the two shipping fees differ, so the order most likely holds two sizes, Medium and Large on the quotation chart. The Alibaba order page (My Orders → order detail) lists the size and colour attribute chosen for each line; that is the fastest way to know which size the photographed sample is. Shipping address and buyer details are not recorded here.

## Order sheet resolves the chart (14 Dec 2026, evening)

The Alibaba order page for the sample order shows both lines as size **48 × 45 × 38 cm**, one White (cow print) at $3.96 and one Green at $5.02 per piece, sold by Hangzhou Hachong Pet Products Co., Ltd. So:

- The listing's own size attribute uses the **quotation chart**. The sample in every photo is the **Extra Large**. The December text (33, 36, 40 cm cubes, 18 × 12 to 24 × 21 cm openings, 7 to 24 kg guidance) does not describe this product and has been taken off the site; the quotation chart is back, with the sample marked as XL.
- **Seller name differs** from the quotation letterhead (a Yiwu office and factory). Confirm with the supplier that the Alibaba storefront and the quotation are the same business, or that one is the factory and the other the trading company.
- **Price gap to raise**: single sample pieces of the XL were sold at $3.96 and $5.02 on the listing, while quotation P-261029 asks $7.50 (10–100) and $6.90 (100–300) for the XL. Ask what the quotation includes that the listing price does not (ears and horns, the 2 cm sponge, packing), or ask them to match the listing price at volume.
- **Launch size**: the Large lock was taken before this was known. The photographed, cat-tested product is the XL. Under the workbook model at $44.99 with paid shipping, the XL clears about $12 per order with 3PL lines (23 percent) and about $15 fulfilled from home (29 percent), both above the 20 percent floor. **Owner's decision, same evening: launch with the Extra Large at $44.99; Medium and Large held.** The pricing block, the Shopify payload (`variant_prices` now carries the two XL variants) and `docs/pricing-policy-2026-12-14.md` follow.
