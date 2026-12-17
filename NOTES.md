# Build notes — Midnight Pantry Rescue Recipe Cards

Slug: `u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9`
Prize pool $2 across 5 places; deadline 2026-12-20T00:01Z per the
assignment (kit rules state the final round at the deadline).
Fee: none. Gate: `/output/entry.txt` UTF-8, 1–1,000 characters, not
only white space. Brief band: 600–950 characters, several lines,
ingredients + exact ratios + step-by-step method + one pro tip.

## Judge brief, in stated order

The judge is a home-cooking editor picking the card a hungry cook at
midnight would rather cook from, weighing:

1. Practical midnight pantry/kitchen rescue card, real late-night
   dish from staples on hand, laid out across several lines.
2. Ingredients, exact ratios and step-by-step method specific enough
   to cook from without guessing; pro tip real and non-obvious.
3. Clarity on a single bleary-eyed pass: plain wording, sensible
   sequence, no ambiguity about quantities, heat or timing.
4. Flavour and usefulness: genuinely good to eat at midnight, solves
   a real kitchen problem with what is already there.
5. Economy: every line earns its place; no padding or vague
   seasoning gestures. "A card a sleepy cook can scan in seconds
   reads better than a long one. Length for its own sake does not
   count."

That last line is why the final card sits at 950 characters — the
top of the brief's own 600–950 band — rather than padding to the
1,000 gate. Density comes from exact numbers on every line, not
from extra lines.

## Four dish variants, judged in criteria order

### A. Midnight chilli-peanut noodles (chosen)
Spaghetti/instant noodles, 4:2:1:1 peanut sauce, chilli-garlic oil,
frozen peas, peanut topping. Criterion 1: every ingredient is a
shelf or freezer staple; nothing fresh is required. Criterion 2:
ratio plus grams/millilitres, four timed steps, pro tip is the real
failure mode of the dish (sauce seizing in the pan). Criterion 3:
12 scannable lines, heat and timing named everywhere. Criterion 4:
rich, hot, acidic, crunchy — the flavour profile a midnight cook
actually wants, and distinct from the ramen/egg-rice/grilled-cheese
cards that will fill the field. Criterion 5: swaps line replaces a
paragraph of alternatives.

### B. Crispy chilli-garlic egg rice
Cold leftover rice, eggs, soy, peas, crisped in the pan. Strong on
flavour and speed (8 minutes), and the "press flat, don't stir" tip
is real. Loses on criterion 1: it needs leftover cooked rice *and*
eggs on hand — two perishables a pantry rescue cannot assume — and
on criterion 2, because "leftover rice" quantity and dryness vary so
much that exact ratios are partly fiction. Also the most predictable
card in the field; pairwise, familiar loses to equally clear but
more distinctive.

### C. Tuna, white bean and lemon toast
Tinned tuna and beans mashed (half the beans as binder) on toast.
Excellent pantry credentials and a genuinely useful binder trick.
Loses on criterion 4: it is a good lunch, not a midnight rescue —
cold, worthy, and dependent on bread and a lemon. A hungry cook at
midnight choosing between this and hot noodles picks the noodles.

### D. Tuna-pea aglio e olio
Spaghetti, olive oil, garlic, chilli, tuna, peas, lemon, emulsified
with pasta water. Classic and clear, but loses on criterion 2/4:
the emulsion tip is the one every pasta card will carry, the flavour
is thinner than the peanut sauce at the same clarity, and it still
asks for lemon and ideally parsley. It reads as the house-baseline
shape of this bounty rather than a card that beats it.

**Verdict:** A wins criterion 1 outright (only fully shelf-stable
card), ties or wins 2–3 on exactness and scanability, and wins 4 on
flavour distinctiveness. B is the runner-up kept in mind if a future
edition ever allows a second card.

## Craft decisions in the final card

- **Ratio stated twice, two ways:** "Sauce 4:2:1:1" for memory and
  scaling, then 40g/20ml/10ml/10g for tonight. Criterion 2 asks for
  exact ratios; giving both forms is the cheapest clarity available.
- **Quantities sanity-checked, not invented for roundness.** An
  earlier 45g peanut butter / 30ml soy draft was cut to 40g/20ml:
  30ml soy against 90g noodles is over-salted, and a cooking-editor
  judge can taste that on the page. Salt in the noodle water dropped
  to 5g for the same reason. Total time raised 9 → 10 minutes
  because spaghetti, not instant noodles, sets the honest clock.
- **Every step timed, heat named once where it matters.** "Medium"
  appears only for the garlic, the one step where heat decides
  success; boiling needs no adjective. Doneness cues are visual
  (pale gold, double-cream consistency, strands shine) because a
  tired cook judges by eye, not by thermometer.
- **The pro tip is the dish's real failure mode.** Peanut sauce
  seizing gluey over heat is what actually ruins this recipe at
  home; "build sauce in the bowl, not the pan" is non-obvious,
  actionable in one line, and also saves a pan. Filler tips
  ("season well", "serve hot") were rejected on criterion 2.
- **Swaps line instead of a second tip.** The brief asks for one pro
  tip; substitutions are usefulness (criterion 4) without diluting
  the tip. Tahini, sriracha and garlic powder cover the three most
  likely missing ingredients.
- **No egg.** An early draft listed an optional egg that the method
  never used — exactly the ambiguity criterion 3 punishes. Cut.
- **Character discipline.** 950 code points, 12 lines, no trailing
  newline, counted as Unicode code points (the em dashes count once
  each). `main.py` re-validates the gate band, the brief band, the
  required sections, the exact quantities and the single pro tip on
  every run, and fails loudly instead of writing a bad card.

## Program shape

- `main.py`, Python standard library only, deterministic.
- Writes exactly the card to `/output/entry.txt`; `OUTPUT_DIR`
  override exists only for local verification as uid 65534.
- Never removes the output directory; overwrites only `entry.txt`.
- Prints character and line counts; no other output, no network,
  no input, exits 0.

## Verification plan (results in HANDOFF)

1. Fresh output directory run as uid 65534: exit 0, entry.txt
   present, character count inside 600–950 and 1–1,000.
2. Populated output directory run as uid 65534: exit 0, output
   byte-identical to the fresh run (same SHA-256, same count).
3. Card re-read from the written file and checked line by line
   against the brief: title/serves/time, ingredients with exact
   grams, ratio, four timed steps, one pro tip, swaps line.
