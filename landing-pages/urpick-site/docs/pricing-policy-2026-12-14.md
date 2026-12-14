# Cat Cave price and shipping policy (locked 14 Dec 2026)

Decision taken by the owner after the research workbook review. Basis: the workbook's sheet 03 conventions with the real quotation price (Extra Large $6.90 at 100–300 pcs), the hooded bed as the logistics analog and a $10 ad cost per order.

**Revision the same evening:** the first lock named the Large. The Alibaba order sheet then showed that both samples, the product in every photo and the one the owner's cat has used, are 48 × 45 × 38 cm, the quotation's Extra Large. The owner moved the launch size to the Extra Large at the same price. Medium and Large are held.

| Item | Decision |
|---|---|
| Launch size | Extra Large only: the photographed, cat-tested sample. The owner's reasoning from the first lock carries over: one size that suits small and medium cats as well covers the range, and the XL covers it at least as well as the Large would have. Medium and Large are held until the XL has sold through its first order. On the site this stays a size choice, not a fit claim, until the interior is measured |
| Extra Large | $44.99 |
| Profit floor | At least 20 percent after-ad margin on revenue per order; profit rolls into the next purchase order |
| Shipping | Customer-paid, flat $9.99 per order within the United States |
| Free shipping | No. The model goes negative below about $48 with free shipping |
| Welcome discount | `Urpick10off`, 10 percent, waitlist subscribers' first order only |
| Returns | Proposed 30-day returns for unused items in their original condition (unchanged) |
| Launch fulfilment | From home for the first order; no 3PL lines |
| Add-on | One or two research candidates (catnip snake, felt maze) as checkout add-ons to a cave order, not as standalone paid products |

## What the 20 percent floor means in practice

Revenue per order is about $52.73 ($44.99 less the discount on half the orders, plus $9.99 shipping). Twenty percent of that is $10.55 per order, so the ad cost per order must stay under:

| Set-up | Max ad cost per order for 20 percent |
|---|---|
| 3PL lines, carrier $10.99 | about $11.50 |
| Fulfilled from home | about $14.70 |
| From home, carrier $8.99 | about $16.70 |
| Free shipping, from home | about $4.70 (not workable) |

For comparison, the Large at $5.50 would have allowed about $13 with 3PL lines and about $16 from home; the XL costs $1.40 more at the factory and about $0.20 more in duty.

## Modelled outcome for the Extra Large

| Scenario | After-ad profit per order | Margin |
|---|---|---|
| $44.99, paid shipping, 3PL lines, carrier $10.99, discount on half the orders | about $12.00 | 23% |
| plus fulfilment from home | about $15.30 | 29% |
| from home, carrier at $12.99 (a larger folded parcel may cost more) | about $13.30 | 25% |
| from home, carrier at $8.99 | about $17.30 | 33% |
| from home at the listing's sample price of $5.02 instead of the quotation's $6.90 | about $17.40 | 33% |
| from home at $49.99 | about $19.90 | 35% |

Break-even ad cost per order at $44.99 is about $22 with 3PL lines and about $25 from home. The waitlist launch emails must land the first orders well under that.

## What is still an assumption

Inbound freight ($3.75 per unit), duty (15 percent placeholder), carrier cost ($10.99, to be replaced by a quote on the folded sample), return reserve ($1.20) and the ad cost ($10). The quotation P-261029 expired on 29 Nov 2026 and is to be reissued; the order sheet confirmed its size chart, and the gap between the quotation's XL price and the listing's sample price ($3.96 and $5.02) is an open question for the supplier. The carrier figure matters more for the XL than it would have for the Large: the folded parcel is bigger.

## Where the decision lives

- `landing/cozy-cat-cave.json` → `pricing` block (`display: false`; `price` stays null so nothing is purchasable before ordering opens).
- `docs/shopify-spec-sync.json` → `variant_prices` for `productVariantsBulkUpdate`, applied when ordering opens.
- `docs/shopify-policies.html` → shipping paragraph updated for the paste into Shopify policies.
- The public site keeps the approved "confirmed before ordering opens" sentences until price and shipping go live together.

## To switch on (when ordering opens)

1. Shopify: `productVariantsBulkUpdate` with the Extra Large prices (Medium and Large variants stay unpriced and get hidden or deleted before the product goes Active); Settings → Shipping and delivery → General profile → United States → one flat rate "Standard" $9.99; product status Active; discount `Urpick10off` limited to the waitlist segment.
2. Site: set `price` per size and `variants[].variantId` in the JSON, replace the two shipping sentences with the flat-rate wording, rebuild, update `test_landing.py` / `test_nav.py` wording checks, deploy.
