# Ur Pick: session summary, 23 December 2026

Repository: arvensierrarealestate-gif/Trading-app, folder landing-pages/urpick-site.
Working branch: claude/relaxed-brown-bm2ob8 (head 82f1cbf). Deploy branch: claude/trading-app-nextjs-setup-1r2LD (head ca47dd6), served by Vercel at urpick.shop and trading-app-3k96.vercel.app.

## 1. Where things stand tonight

| Area | State |
|---|---|
| Live site | Monogram-only header, "Ur Pick" meta description, Cat Cave preview page, Calm Collar preview page and catalog card. Both pages in preview: no price, no checkout, "Notify me" box. |
| Cat Cave measurements | Withdrawn. Nothing on the site until the real unit is taped. |
| Calm Collar page | Live as a preview. Copy matches the 23 Dec status report: slide buckle, unverified ingredient, no wear time, renders labelled. |
| Calm Collar ad | v1 approved: 45.5 s, 9:16, voice-over, built from the nine renders. Saved in the repo. Not published. |
| Supplier, sample, RFQ | Untouched. Nothing sent, nothing bought. |
| Arcads | 16 credits spent (one voice take). 7,253 of 8,039 remain, period renews 18 Jan 2027. |
| Shopify | Untouched this session. Collar and Cat Cave remain drafts. |

## 2. What was done, in order

### 2.1 Cat Cave interior measurements (withdrawn)

- Three tape-measure photos were published to the gallery, specs and FAQ (commit 994f7bd).
- You pointed out the taped unit's texture differs from the product on the site. Confirmed: long-pile yellow trim, glossy lining and black base binding versus the smooth beige plush. The measurements were withdrawn and the JSON, template and tests restored (commit 3570cd6).
- Built `tools/measure-overlay.html`, a browser tool that draws dimension lines with labels over any photo and exports a PNG. Working branch only.
- You asked me to measure from the photo of your real unit; I cannot without a reference object in frame. Photo protocol given: a sheet of letter paper or a card beside the opening, four shots. Rule set: if it is not working, nothing is published.

### 2.2 Live-site check and header

- The live hosts are blocked for this session's environment, so the deploy branch was rendered locally and screenshots sent.
- The wordmark beside the monogram was redundant; removed on all layouts, monogram sized 48 by 38 px (42 by 34 on phones), SVG carries an accessible "Ur Pick" label. Meta description changed from "UrPick" to "Ur Pick".
- Working commit 38332c2, deploy be69339. You confirmed it looks right.

### 2.3 Calm Collar product page and catalog card

- Your `apply_collar_patch.py` command referred to a script that does not exist in this repository or its history. The page was built directly instead.
- Nine images you sent were converted to 1000 px gallery JPEGs and 320 px thumbnails: collar, wearing, fitting, two-finger check, trim, pack, tin, window, rest.
- `landing/calm-collar.json` added: slug calm-collar, Cats, Comfort and Play, preview status, price null, one Purple variant, eleven FAQs, four hero angles (problem, education, multi-cat, product) all without video, Shopify handle and SKUs recorded, 2/3/6 pack ladder stored with display off.
- Template generalised so a second product carries its own labels: per-product spec rows and care rows, configurable section titles and benefits heading, size guide hidden when a product has no sizes, hero video button hidden when an angle has no footage, gallery source note appended. Homepage detail view reads the same fields. Cat Cave output unchanged.
- Your status report arrived mid-build and changed the copy: buckle is a slide buckle, not breakaway, with supervised-wear advice; band about 48 cm before trimming; the tin's 25-inch neck figure noted as conflicting; active ingredient described as unverified until confirmed in writing; no day count anywhere; essential-oil-free not claimed; the maker-funded study described as one on a branded collar that is not this product; the four one-star themes (no effect, loosening, irritation, smell) answered in the FAQ.
- Tests: nav suite updated for two real products (13 catalog entries, two cards centred under the tabs, no swatch row for a single colour); landing suite gained a collar smoke block. Results on the working branch: landing 174/174, nav 419/419, API 39/39. On the deploy build without the box angle: landing 171/171.
- Working commits bd32ea4 and 31fc2b4. Deploy commit ca47dd6. You confirmed it looks right.

Two gaps against your report: no collar-and-tin packshot was among the images, so the plain collar leads the gallery; and the drop-in zip was never in this repo.

### 2.4 Calm Collar ad: clone of Gentle Paws Ad 6

- Four competitor videos reviewed by contact sheet: Ad 3 (2 min vet-tech talk), Ad 4 (12 s offer bumper), Ad 5 (97 s founder and warehouse story), Ad 6 (61 s comment-reply explainer). You chose Ad 6, voice-over only, existing renders, waitlist call to action.
- Ad 6 was extracted at two frames per second and every caption read to get the exact beat order. Beat map written: four beats kept (hook, question cards, "goes where the cat goes", fitting), three rewritten (honest answer, mechanism as design, slide buckle), three cut (no lavender or chamomile, vet recommended, 120,000 homes testimonials), and the refund plus buy-two offer replaced by "Get first access at urpick.shop". Question cards carry no usernames.
- Silent animatic built locally with ffmpeg: Ken Burns moves over the renders, Inter captions, cream background, plum monogram end card. No credits.
- Voice-over generated once in Arcads, voice "Judy" (calm, American, middle-aged), 44.4 s, 16 credits. Brand spelled "Your Pick" for pronunciation. Pauses detected and every cut moved to its sentence. Final runtime 45.5 s, loudness normalised, no music.
- You approved v1. Saved at `docs/ads/calm-collar-ad6-clone-v1.mp4` (7.4 MB) with the beat map at `docs/calm-collar-ad-clone-ad6-2026-12-23.md`. Commit 82f1cbf.
- The Arcads voice picker registered a click on "Heather"; nothing was generated with it.

## 3. Files that matter

| Path (under landing-pages/urpick-site) | What it is | Branch |
|---|---|---|
| landing/calm-collar.json | Calm Collar page and card config | both |
| landing/cozy-cat-cave.json | Cat Cave config, no measured block | both; deploy copy lacks the box angle |
| landing/template.html, index.src.html | Shared product template and homepage, now multi-product | both |
| assets/photos/calm-collar-*.jpg | Nine renders plus thumbnails | both |
| tools/build.py, tools/test_landing.py, tools/test_nav.py | Build and the two browser suites | both |
| tools/measure-overlay.html, docs/measure-overlay-example.png | Measurement annotation tool | working only |
| assets/video/ad03-box-draft.* | Cat Cave box-angle draft | working only |
| docs/calm-collar-ad-clone-ad6-2026-12-23.md | Ad 6 beat map, script, claims check | working only |
| docs/ads/calm-collar-ad6-clone-v1.mp4 | Approved ad v1 | working only |
| docs/calming-collar-ad-validation-2026-12-15.md | Earlier validation report with the conditions | working only |

Deploy pattern, for the record: reset the deploy branch to origin, check out the site folder from the working branch, strip the box angle and the measure tool, rebuild, run the three suites, commit, push.

## 4. Standing rules kept this session

No fabricated reviews, ratings, prices, claims or scarcity. No price, delivery, stock, health or behaviour-outcome claims on pages or in the ad. No measurements until the real unit is taped. Bruce photos off the site. Supplier details and your personal details out of the repo. No Arcads spend without your yes (the one take was approved). No products bought, no suppliers contacted, no ads launched.

## 5. Open decisions, yours to call

1. Send the supplier RFQ asking for the active ingredient in writing. Gates the collar's sale, the wear-time and neck-range figures, the essential-oil statement and the breakaway question.
2. Rename the cloud environment "Trading-app (UrPick)" to remove the parentheses, so a future session can load urpick.shop directly instead of rendering the deploy branch locally.
3. Real sample: tape the Cat Cave interior (or send reference-object photos), and photograph and film the collar to replace the renders on the page and in the ad.
4. Ad follow-ups, each a spend: a Heather voice take as v2, a music bed, a full-bleed crop, clones of Ads 3, 4 or 5.
5. Waitlist flow: the ad sends people to "Get first access at urpick.shop"; the Notify me box on the collar page is where they land, so confirm that is the experience you want before the ad runs.
6. Older items unchanged: XL pricing sign-off for the Cat Cave, supplier re-quote questions, box-angle reshoot, Shopify theme urgency blocks to remove before any publication, regulatory position with counsel before any efficacy copy.

## 6. Numbers

| Item | Value |
|---|---|
| Arcads credits spent this session | 16 |
| Arcads credits remaining | 7,253 of 8,039 |
| Ad v1 runtime | 45.5 s |
| Voice take length | 44.4 s |
| Test results, working branch | 174 landing, 419 nav, 39 API, all passing |
| Test results, deploy build | 171 landing, 419 nav, 39 API, all passing |
| Collar gallery images | 9 |
| Catalog cards live | 2 (Cat Cave, Calm Collar) |
