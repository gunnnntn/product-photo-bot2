# Strategy — The Product Photo Prompt Formula

## Brief constraints (kit RULES.txt)

- One reusable fill-in image-prompt formula + one filled example on a
  specific small product.
- Total under 120 words AND 1–780 characters (hard gate).
- Judge criteria, in order:
  1. Truly a studio e-commerce product-photo prompt formula: fill-in
     template + filled example.
  2. ALL photography decisions locked as slots: lighting, background,
     camera angle, lens, style.
  3. Reusable: a new product drops in by swapping 1–2 words.
  4. Filled example is a specific small product, a scene that could be
     photographed for real.
  5. Plain and compact, paste-ready into an image tool today.

## Brainstorm (12 candidates, different angles)

1. **Generic quality stack** — "Professional product photo of [PRODUCT] on
   white background, ultra detailed, 8K, studio lighting, high quality."
   Critique vs #1/#2: it is a prompt, but no decision is actually locked —
   "studio lighting" and "high quality" are wishes, not slots; no angle,
   no lens, no framing. This is also the cliché first answer every
   entrant writes (duplicate risk, L-015). REJECT.
2. **Lifestyle scene** — product on a kitchen counter, morning window
   light, coffee cup beside it. Critique: fails #1 (not studio
   e-commerce), fails #3 (props/scene must be rewritten per product),
   lighting unrepeatable. REJECT.
3. **Flat-lay top-down** — 90° overhead, props arranged around product.
   Critique: angle locked, but props break the 1–2 word swap (#3) and
   many small products read badly from directly above; lens/lighting
   still vague. REJECT.
4. **Luxury dark moody** — black backdrop, single rim light, dramatic
   shadows. Critique: style locked, but it is a niche look, not general
   e-commerce (#1); dark scenes hide label detail and true color, which
   sellers need. REJECT as the main formula.
5. **Hero low-angle** — camera below product, dramatic sky gradient.
   Critique: fun for ads, wrong for a catalog listing (#1); gradient
   background and drama fight "plain & compact" (#5). REJECT.
6. **Macro detail formula** — extreme close-up, texture and stitching.
   Critique: only works for textured goods; fails #3 reusability across
   arbitrary small products and doesn't show the whole product. REJECT.
7. **Infographic callouts** — product centered with labeled feature
   arrows and text boxes. Critique: image tools garble generated text;
   not a photograph (#4 scene can't be shot as-is); layout slots eat the
   word budget. REJECT.
8. **360° spin set** — "same setup, 12 angles every 30°". Critique:
   clever, but the brief asks for one formula + one example; a set
   instruction is not a single paste-ready prompt (#5) and the example
   can't show it within budget. REJECT.
9. **Marketplace-compliant pure white** — RGB 255,255,255 background,
   product fills 85% of frame, no shadow. Critique: strong on #1/#3 and
   very real (Amazon-style), but "no shadow" floating look is less
   forgiving in image tools and it reads as one marketplace's rulebook
   rather than a general studio formula; still no lens/angle locks
   unless added. Strong runner-up; its framing percentage idea was kept.
10. **Seasonal/props formula** — swap [SEASON] props around the product.
    Critique: fails #3 in spirit (scene changes, not just product) and
    #5 compactness; props invite warped objects. REJECT.
11. **UGC handheld** — phone photo, hand holding product, natural light.
    Critique: opposite of studio (#1); hands are the classic image-tool
    failure. REJECT.
12. **Measured studio lock (CHOSEN)** — every decision given a number or
    a named tool: seamless [COLOR] backdrop, three-quarter view with
    camera 30° above, 85mm lens at f/8, large softbox 45° left + white
    fill card right, even lighting, soft shadow beneath, product fills
    70% of a square frame, sharp label, true colors, clean minimal
    style, negative locks (no hands/props/reflections/warped text).
    Only two placeholders: [PRODUCT] and [COLOR].

## Why candidate 12 wins, criterion by criterion

1. It is unmistakably a studio e-commerce formula: seamless backdrop,
   softbox + fill card, square catalog framing — plus a filled example
   repeating the same sentence with placeholders resolved.
2. All five decisions are locked slots, most of them measurable:
   lighting (softbox 45° left, fill card right, even, soft shadow),
   background (seamless [COLOR] backdrop), angle (three-quarter, 30°
   above), lens (85mm at f/8), style (clean minimal, true colors).
3. Reuse = swap [PRODUCT] (and optionally [COLOR]); nothing else in the
   sentence depends on the product, so the swap really is 1–2 words.
4. Example product is small and specific — a matte-black earbuds case on
   light-gray — a scene any studio could shoot exactly as written.
5. Two plain sentences, labeled Formula:/Example:, paste-ready as-is;
   the negative locks (no hands, props, reflections, warped text) target
   the known failure modes of image tools without extra explanation.

## Word/character budget

Mirroring the full sentence in the example is deliberate: it proves the
swap works. That doubles the length, so every clause had to earn its
words; filler adjectives ("stunning", "premium", "ultra-detailed") were
cut in favor of numbers. Final entry is asserted in main.py:
under 120 words and within 1–780 characters (measured counts are printed
on every run).
