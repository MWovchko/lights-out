#!/usr/bin/env python3
"""Flip darkdorms.com from the $10.99 preorder to the $19.99 regular price.
Run from the repo root: python3 tools/switch-to-regular.py
Safe to run twice (it skips text that is already changed)."""
import re, sys, pathlib

R = pathlib.Path(__file__).resolve().parent.parent
EDITS = {
  "site.js": [
    ('var PRICE_MODE = "preorder";', 'var PRICE_MODE = "regular";'),
    (re.compile(r"var SPOTS_LEFT = \d+;"), "var SPOTS_LEFT = 0;"),
  ],
  "index.html": [
    ("Preorder for $10.99 (regularly $19.99).", "$19.99 per strip, dropped off at your room."),
    ("Text: Sleep in the dark. Even in a dorm. $10.99 preorder.", "Text: Sleep in the dark. Even in a dorm."),
    ('href="#order">Preorder $10.99</a>', 'href="#order">Order $19.99</a>'),
    ("Preorder for <s>$19.99</s> $10.99</a>", "Order for $19.99</a>"),
    ("<b>Preorder below</b>", "<b>Order below</b>"),
    ("<p>Preorder price is <b>$10.99</b> for everyone. Regular price will be $19.99.</p>",
     "<p>One price for everyone: <b>$19.99</b> per strip.</p>"),
    ('<div class="price"><s aria-label="Regular price $19.99">$19.99</s><strong>$10.99</strong><span>preorder price, per strip</span></div>',
     '<div class="price"><strong>$19.99</strong><span>per strip</span></div>'),
    ('id="orderBuy">Preorder for $10.99</a>', 'id="orderBuy">Order for $19.99</a>'),
    ('<div class="p"><s>$19.99</s><b>$10.99</b></div>', '<div class="p"><b>$19.99</b></div>'),
    ('data-buy tabindex="-1">Preorder</a>', 'data-buy tabindex="-1">Order</a>'),
  ],
  "terms.html": [
    ("The preorder price is $10.99 per strip (regular price $19.99),", "The price is $19.99 per strip,"),
  ],
}
SHARED = [  # header button + og alt on the other pages
  ('href="/#order">Preorder $10.99</a>', 'href="/#order">Order $19.99</a>'),
  ("Text: Sleep in the dark. Even in a dorm. $10.99 preorder.", "Text: Sleep in the dark. Even in a dorm."),
]
EDITS["oru.html"] = list(EDITS["index.html"])  # ORU landing page shares the home page copy
for f in ["404.html", "privacy.html", "terms.html", "thank-you.html"]:
    EDITS.setdefault(f, []).extend(SHARED)

changed = 0
for f, pairs in EDITS.items():
    p = R / f; s = p.read_text(); before = s
    for old, new in pairs:
        if isinstance(old, re.Pattern): s = old.sub(new, s)
        elif old in s: s = s.replace(old, new)
    if s != before: p.write_text(s); changed += 1; print("updated", f)
left = [f for f in ["index.html","oru.html","404.html","privacy.html","terms.html","thank-you.html"] if "10.99" in (R/f).read_text()]
if left: print("WARNING: $10.99 still appears in", left); sys.exit(1)
print("done," , changed, "files changed")
