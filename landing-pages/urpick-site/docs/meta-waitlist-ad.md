# Meta waitlist ad: setup and copy (19 Nov 2026)

Goal: waitlist signups (Lead) for the UrPick Cozy Cat Cave. No price, delivery time, stock, health or behaviour claims; nothing the landing page does not say.

## Links (one per video)
- Problem angle: https://urpick.shop/products/cozy-cat-cave?angle=problem&utm_source=meta&utm_medium=paid&utm_campaign=waitlist&utm_content=problem
- Story angle:   https://urpick.shop/products/cozy-cat-cave?angle=story&utm_source=meta&utm_medium=paid&utm_campaign=waitlist&utm_content=story

## Campaign settings
- Objective: Leads · Conversion location: Website · Pixel 1613678656642540 · Event: Lead
- One ad set: Advantage+ audience, suggestions "cat owners", "pet supplies"; United States; 25–64; Advantage+ placements
- Budget: small daily test for 5–7 days, then move spend to the lower cost-per-Lead ad
- Two ads, same ad set, one per video

## Ad 1 · Problem angle (video: cat on the chair)
- Primary text: Your cat took your favorite spot. Give them one of their own. The UrPick Cozy Cat Cave is a cozy little hideaway for the cat who thinks every piece of furniture belongs to them. Join the waitlist to hear first when ordering opens, with 10% off your first order.
- Headline: Their own little spot is waiting.
- Description: Join the waitlist. 10% off your first order.
- Call to action button: Sign Up

## Ad 2 · Story angle (video: Bruce)
- Primary text: I pay the mortgage. Bruce owns the house. The chairs, the couch, the good blanket. This little cave is the one spot in the house that is actually his. Join the UrPick waitlist to hear first when ordering opens, with 10% off your first order.
- Headline: Give your cat a corner that is theirs.
- Description: Join the waitlist. 10% off your first order.
- Call to action button: Sign Up

## Short variants (if Meta trims text)
- Problem: Your cat took your favorite spot. Give them one of their own. Join the waitlist, 10% off your first order.
- Story: Bruce owns the house. This cave is the one spot that is actually his. Join the waitlist, 10% off your first order.

## Before launch
1. Domain verified (meta tag on the site, Verify pressed in Business Settings → Domains).
2. Aggregated Event Measurement: urpick.shop → Lead first, ViewContent second.
3. Test Events: open the landing page, join the waitlist with a fresh email; PageView, ViewContent, Lead must appear.
4. Welcome email arrives from UrPick <hello@urpick.shop>.

## Measuring
- Meta: Leads and cost per Lead per ad (utm_content tells them apart).
- Shopify: Customers tagged `waitlist:urpick-cat-cave`; each note carries utm_content, so signups per angle can be counted.

## Static ads (11 Dec 2026)
Design canvas: https://claude.ai/artifact/1TjJr5mJo2d4urgi2HWqur (export each artboard as PNG at 1×; sizes are already 1080 px).
Built from the competitor read: the contrast structure (Cattasaurus's one benefit-led winner), the hideaway angle (Inbuyus's two 30-day-plus runners), and the Why UrPick privacy line. No sale or scarcity copy.
- Ad 1 · Contrast · 4:5 · real photo (cat inside, close) · "Your cat took your favorite spot." / "Give them one of their own." · Join the waitlist · 10% off your first order. Hear first when ordering opens.
- Ad 2 · Hideaway · 4:5 · real photo (room) over a cream panel · "A little hideaway of their own." / "Cozy. Enclosed. Just for them."
- Ad 3 · Privacy, product-led · 4:5 · three-quarter render on sand · "Because even cats need a little privacy." · three feature chips from the landing-page highlights (enclosed cave with one front opening, plush trim around the entrance, cushioned floor).
- Ad 4 · Contrast · 9:16 Stories/Reels · real photo (door).
- Ad 5 · Hideaway · 1:1 · split layout.
Ads Manager: add each as a separate ad in the same ad set with the matching angle link (`utm_content=static-contrast`, `static-hideaway`, `static-privacy`) so statics can be compared with the video.

## UGC cut and CTA variations (15 Dec 2026)

Footage: five real phone clips of the owner's cat in the Cow Print Extra Large sample. Draft v3 (22.5 s, 9:16, captions, Arcads voice "Sandra", acoustic bed) was **approved by the owner on 15 Dec 2026**. Four finals were cut the same day for the first test: CTA 1 and CTA 4, each in the Sandra and Judy voices, identical for the first 16.5 seconds. Files are named `catcave-ugc-cta<1|4>-<sandra|judy>.mp4` and are held outside this repository (owner's download plus the Arcads project for the voice and music assets). Upload each with its own link from the table below; the voice is not in the link, so note it in the ad name in Ads Manager (for example `cta1-sandra`). Arcads project: brand "UrPick", project "Cozy Cat Cave UGC waitlist ad".

Five closes drafted; the first six seconds of each ad stay identical, only the close changes. One link per variation so the signup carries the variation into Shopify:

| # | Close (voice) | Caption | Meta button | Link |
|---|---|---|---|---|
| 1 | Cozy Cat Cave, by UrPick. Join the waitlist at UrPick dot shop. | Cozy Cat Cave by UrPick / Join the waitlist at urpick.shop | Sign up | https://urpick.shop/?utm_source=meta&utm_medium=paid&utm_campaign=catcave-waitlist&utm_content=cta1-join |
| 2 | Cozy Cat Cave, by UrPick. We're opening orders soon. Join the waitlist and you'll hear first. | Opening soon / Be first to hear at urpick.shop | Sign up | https://urpick.shop/?utm_source=meta&utm_medium=paid&utm_campaign=catcave-waitlist&utm_content=cta2-first |
| 3 | Cow Print or Green Dino. Tell us which one you'd choose at UrPick dot shop. | Cow Print or Green Dino? / Pick yours on the waitlist | Learn more | https://urpick.shop/?utm_source=meta&utm_medium=paid&utm_campaign=catcave-waitlist&utm_content=cta3-edition |
| 4 | Put your cat's name on the list. UrPick dot shop. | Add your cat to the list / urpick.shop | Sign up | https://urpick.shop/?utm_source=meta&utm_medium=paid&utm_campaign=catcave-waitlist&utm_content=cta4-catname |
| 5 | Where does your cat actually sleep? If the answer is "anywhere but the bed you bought", the waitlist is at UrPick dot shop. | Where does your cat actually sleep? / Waitlist at urpick.shop | Learn more | https://urpick.shop/?utm_source=meta&utm_medium=paid&utm_campaign=catcave-waitlist&utm_content=cta5-question |

"Soon" in #2 is used without a date and must stay that way. #3 depends on the edition choice on the form (below). #4 collects no name; "put your cat's name on the list" is the invitation, the form still asks only for an email.

### Reading the result in Shopify
`api/subscribe.js` now writes filterable tags as well as the note: `ad:<utm_content>` (the variation), `camp:<utm_campaign>`, `utm:<utm_source>` and `edition:<cow-print|green-dino>`. In Shopify admin → Customers → Segments, a filter such as `customer_tags CONTAINS 'ad:cta4-catname'` counts the signups per variation, and `customer_tags CONTAINS 'edition:green-dino'` shows edition demand before the purchase order is placed.

### Edition choice on the website form
The "Join the UrPick pack" form on urpick.shop has an optional second chip row: Cow Print cave, Green Dino cave, Not sure yet. Nothing is pre-selected and the field is not required. The Cat Cave landing page already sends the selected edition with its waitlist signup.
