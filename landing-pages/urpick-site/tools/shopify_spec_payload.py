#!/usr/bin/env python3
"""Build the Shopify sync payload for the Cat Cave from landing/cozy-cat-cave.json.

The website is the source of truth for product wording. This script turns the
current JSON into the two things the Shopify Admin API needs so that the store
says exactly what the site says:

  1. metafieldsSet input: one `urpick.*` metafield per spec line on the product,
     plus `size_cm` / `size_in` on each of the six variants.
  2. The product description HTML (the same drawers as the website product page).

It writes docs/shopify-spec-sync.json. Nothing here talks to Shopify; the next
authenticated session pastes `metafields` into `metafieldsSet(metafields: $m)`
in batches of 25 and `descriptionHtml` into `productUpdate`. Metafield types
must match the definitions created on 17 Nov 2026 (README); query
`metafieldDefinitions(namespace: "urpick")` first and adjust `type` if any differ.

Run again whenever the JSON changes (for example when the sample is measured).
"""
import json, html, pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parents[1]
L = json.loads((ROOT / "landing" / "cozy-cat-cave.json").read_text())
S = L["specs"]; SH = L["shopify"]
PRODUCT_GID = f"gid://shopify/Product/{SH['productId']}"
NS = "urpick"

def faq(id_):
    return next((f["a"] for f in L["faq"] if f["id"] == id_), "")

sizes = L["sizes"]
size_guide = [{"id": z["id"], "name": z["name"], "cm": z["cm"], "in": z["in"],
               **({"opening_cm": z["opening_cm"]} if "opening_cm" in z else {}),
               **({"pet_kg": z["pet_kg"]} if "pet_kg" in z else {})} for z in sizes]

whats_included = ("The cat cave with one removable cushion; the supplier lists no other accessories. "
                  "The full contents list is confirmed on our sample before ordering opens.")

product_fields = [
    ("external_dimensions", "multi_line_text_field", S["external"]),
    ("interior_dimensions", "multi_line_text_field", S["interior"]),
    ("entrance", "multi_line_text_field", S["entrance"]),
    ("weight", "multi_line_text_field", S["weight"]),
    ("materials", "multi_line_text_field", S["materials"]),
    ("construction", "multi_line_text_field", S["construction"]),
    ("care", "multi_line_text_field", S["care"]),
    ("safety", "multi_line_text_field", S["safety"]),
    ("size_guide", "json", json.dumps(size_guide, ensure_ascii=False)),
    ("sizes_note", "multi_line_text_field", L["sizesNote"]),
    ("fit_tip", "multi_line_text_field", f'{L["fitTip"]["title"]}. {L["fitTip"]["text"]}'),
    ("whats_included", "multi_line_text_field", whats_included),
    ("specs_confirmed", "boolean", "false"),
    ("pending_items", "list.single_line_text_field", json.dumps(L["missing"], ensure_ascii=False)),
    ("shipping_summary", "multi_line_text_field", L["shipping"]["summary"]),
    ("returns_summary", "multi_line_text_field", L["returns"]["summary"]),
]
metafields = [{"ownerId": PRODUCT_GID, "namespace": NS, "key": k, "type": t, "value": v} for k, t, v in product_fields]

by_id = {z["id"]: z for z in sizes}
for colour, ids in SH["variantIds"].items():
    for sz, vid in ids.items():
        z = by_id[sz]
        gid = f"gid://shopify/ProductVariant/{vid}"
        metafields.append({"ownerId": gid, "namespace": NS, "key": "size_cm", "type": "single_line_text_field",
                           "value": " × ".join(str(c) for c in z["cm"]) + " cm"})
        metafields.append({"ownerId": gid, "namespace": NS, "key": "size_in", "type": "single_line_text_field",
                           "value": " × ".join(str(c) for c in z["in"]) + " in"})
        metafields.append({"ownerId": gid, "namespace": NS, "key": "availability_note", "type": "single_line_text_field",
                           "value": "Not yet confirmed for this colour; price placeholder until the supplier confirms."})

def e(s): return html.escape(s, quote=False)
rows = "".join(f"<tr><th scope=\"row\">{e(z['name'])}</th><td>{' × '.join(map(str, z['cm']))} cm</td><td>{' × '.join(map(str, z['in']))} in</td></tr>" for z in sizes)
heroes = [v for v in L["variants"] if v.get("status") == "hero"]
drawers = [
    ("What it solves", "<br><br>".join(f"<b>{e(b['title'])}.</b> {e(b['text'])}" for b in L["benefits"])),
    ("How it works", "<br>".join("• " + e(h) for h in L["highlights"] + [f"{v['edition']}: {v['detail'].lower()}" for v in heroes])),
    ("How to use it", e(faq("intro"))),
    ("What to expect", e(faq("use"))),
    ("Who it’s for", "Cats who like an enclosed spot. Three supplier-listed external sizes are in Dimensions &amp; fit below; which size each colour is sold in is confirmed with the catalog."),
    ("What’s included", e(whats_included)),
    ("Dimensions &amp; fit", f"<table><thead><tr><th>Size</th><th>cm</th><th>in</th></tr></thead><tbody>{rows}</tbody></table><p>{e(L['sizesNote'])}</p><p><b>External size:</b> {e(S['external'])}<br><b>Usable interior:</b> {e(S['interior'])}<br><b>Entrance:</b> {e(S['entrance'])}<br><b>Weight:</b> {e(S['weight'])}</p><p><b>{e(L['fitTip']['title'])}.</b> {e(L['fitTip']['text'])}</p>"),
    ("Materials &amp; care", f"<b>Materials:</b> {e(S['materials'])}<br><b>Construction:</b> {e(S['construction'])}<br><b>Care:</b> {e(S['care'])}<br><b>Safety:</b> {e(S['safety'])}"),
    ("Questions", "<br><br>".join(f"<b>{e(f['q'])}</b> {e(f['a'])}" for f in L["faq"])),
    ("Shipping &amp; returns", e(L["shipping"]["summary"]) + " " + e(L["returns"]["summary"])),
]
description = "".join(f"<h3>{t}</h3><p>{b}</p>" if not b.startswith("<table") else f"<h3>{t}</h3>{b}" for t, b in drawers)

# Locked prices (landing JSON `pricing.bySize`) for productVariantsBulkUpdate; applied only when ordering opens.
PR = L.get("pricing", {})
variant_prices = []
for colour, ids in SH["variantIds"].items():
    for sz, vid in ids.items():
        if PR.get("bySize", {}).get(sz) is not None:
            variant_prices.append({"id": f"gid://shopify/ProductVariant/{vid}", "price": f'{PR["bySize"][sz]:.2f}'})

out = {
    "generated": datetime.date.today().isoformat(),
    "source": "landing/cozy-cat-cave.json",
    "product": {"id": PRODUCT_GID, "handle": SH["handle"], "status_note": SH["status"]},
    "how_to_apply": [
        "1. graphql_query: metafieldDefinitions(ownerType: PRODUCT, namespace: \"urpick\", first: 30) { nodes { key type { name } } } and the same for PRODUCTVARIANT; fix any `type` below that differs.",
        "2. graphql_mutation: metafieldsSet(metafields: $m) { metafields { key } userErrors { field message } } with `metafields` split into batches of 25.",
        "3. graphql_mutation: productUpdate(product: {id, descriptionHtml}) with `descriptionHtml`.",
        "4. Leave specs_confirmed false and the product Draft until the supplier signs off one size chart and the price is set.",
    ],
    "pricing_locked": {"decidedOn": PR.get("decidedOn"), "bySize": PR.get("bySize"), "shipping": PR.get("shipping"), "welcomeDiscount": PR.get("welcomeDiscount"),
                       "apply_when": "ordering opens: productVariantsBulkUpdate(productId, variants: $variant_prices), then a flat US$9.99 rate in Settings > Shipping and delivery, then status ACTIVE"},
    "variant_prices": variant_prices,
    "metafields": metafields,
    "descriptionHtml": description,
}
dest = ROOT / "docs" / "shopify-spec-sync.json"
dest.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
print(f"{dest.relative_to(ROOT)}: {len(metafields)} metafields, description {len(description)} chars")
