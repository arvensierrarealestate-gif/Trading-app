# Zendrop draft check: handoff (16 Dec 2026)

Zendrop was installed on the UrPick Shopify store on 16 Dec 2026 and the owner imported candidate listings as **drafts** (not on the Online Store channel). This session's Shopify sign-in had expired, so the check runs in a fresh session.

## What to run

1. `appInstallations`: confirm Zendrop is listed, note its access scopes.
2. `products(query: "status:draft")`: list the imported drafts with vendor, variants, options, prices, weights, descriptions and images.
3. Confirm no draft is published to any sales channel.

## Compare against

- `supplier-spec-2026-12-14.md` for the Cat Cave: launch size is Extra Large 48 × 45 × 38 cm (quotation chart); one removable cushion; plush over 2 cm sponge, PP cotton fill; non-slip bottom; ears/horns and pom-pom present. Reject listings that only offer 33 / 36 / 40 cm cubes. Compare Zendrop unit cost and shipping time with the Alibaba sample prices recorded in the spec.
- `calming-collar-ad-validation-2026-12-15.md` section 14 for the collar: pheromone type, 30 days per collar, two per box, breakaway clasp, no lavender / chamomile / tea tree or other essential oils. Flag every listing claim that would need substantiation before it could appear in an ad or on the site.

## Rules that still apply

- No site, `site/` or deploy-branch changes from this check.
- Supplier names, costs and contact details from the drafts stay out of the repo; summarise in chat.
- Drafts stay drafts until the owner decides.
