# Midnight Chilli-Peanut Noodles

Entry for the make.fun bounty **Midnight Pantry Rescue Recipe Cards**
(`u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9`):
a structured, multi-line recipe card for a real late-night dish built
from pantry staples — ingredients, exact ratios, a step-by-step method
and one pro tip — judged head to head on usefulness, clarity and
flavour. The card runs 950 characters, inside the brief's 600–950
band and under the strict 1,000-character gate.

`main.py` (Python standard library only) validates the card and writes
it, byte-identical on every run, to `/output/entry.txt` with no
trailing newline.

## The card

```text
MIDNIGHT CHILLI-PEANUT NOODLES
Serves 1 | 10 min | 1 pan + 1 bowl
INGREDIENTS: 90g spaghetti/instant noodles; 40g frozen peas
Sauce 4:2:1:1 — 40g peanut butter, 20ml soy, 10ml vinegar/lime, 10g honey/sugar
15ml oil, 2 sliced garlic cloves, 1 tsp chilli flakes; 2 tbsp peanuts/spring onion
METHOD
1. Boil noodles in 1L water + 5g salt, 1 min shy of pack time; peas in for last 60 sec. Save 120ml water, drain.
2. Whisk sauce in serving bowl; whisk in 60ml hot noodle water, 1 tbsp at a time, to double-cream consistency.
3. Heat oil on medium; fry garlic + chilli 30-45 sec to pale gold, never brown. Pour sizzling oil over sauce.
4. Add noodles, toss 60 sec, loosening with saved water 1 tbsp at a time till strands shine. Top, eat at once.
PRO TIP: Build sauce in the bowl, not the pan — peanut sauce over heat seizes gluey; off-heat tossing stays glossy.
SWAPS: Tahini for peanut butter; sriracha for flakes; 1 tsp garlic powder in sauce for fresh.
```

## Why this dish wins a midnight rescue

- **Truly cupboard-only.** Spaghetti or instant noodles, peanut
  butter, soy, vinegar, honey or sugar, oil, garlic, chilli flakes and
  frozen peas are shelf or freezer staples. No shop trip, no fresh
  herb, no lemon that has to exist, no egg that has to be in date.
  Even the garlic has a powder swap, and the topping is peanuts from
  the same jar's neighbourhood.
- **A ratio, not just a list.** The sauce is stated as 4:2:1:1
  (peanut butter : soy : acid : sweet) *and* in grams and millilitres
  for one serving, so a cook can scale it half-asleep or rebuild it
  from memory next week. The ratio is the part of the card that keeps
  working after the card is gone.
- **Balanced, not just rich.** 40g peanut butter against 20ml soy,
  10ml acid and 10g sweet for 90g noodles is rich without tipping
  salty or cloying; the acid is what stops peanut sauce tasting flat
  at midnight, and the chilli-garlic oil poured over the top adds the
  aromatic layer a plain whisked sauce lacks.
- **Timed for a tired cook.** Every step carries a number: 1 minute
  shy of pack time, peas for the last 60 seconds, garlic 30–45
  seconds to pale gold and never brown, a 60-second toss. Heat is
  named ("medium"), and the doneness cues are visual ("double-cream
  consistency", "till strands shine") so nobody has to guess.
- **One real pro tip.** Peanut sauce cooked in a pan seizes and turns
  gluey — the classic failure of this dish. Building the sauce in the
  serving bowl and tossing off the heat is the non-obvious fix, and it
  also saves washing a second pan.
- **Economy.** Twelve lines, each earning its place: title,
  serves/time/kit, three ingredient lines, four numbered steps, one
  pro tip, one swaps line. Nothing repeats, no vague "season to
  taste" gestures.

## Scaling the sauce

The 4:2:1:1 ratio scales linearly; noodle water scales with it.

| Servings | Noodles | Peanut butter | Soy | Vinegar/lime | Honey/sugar | Noodle water into sauce |
|---|---|---|---|---|---|---|
| 1 | 90g | 40g | 20ml | 10ml | 10g | 60ml, more to loosen |
| 2 | 180g | 80g | 40ml | 20ml | 20g | 120ml, more to loosen |
| 4 | 360g | 160g | 80ml | 40ml | 40g | 240ml, more to loosen |

For two or more, fry the garlic and chilli in 15ml oil per serving
and use the biggest bowl you own — tossing room is what keeps the
sauce glossy instead of clumped.

## Timing map (10 minutes, one cook)

- 0:00 — 1L water on to boil with 5g salt; sauce ingredients into
  the serving bowl while it heats.
- ~3:00 — noodles in; set a timer for 1 minute shy of pack time.
- Last 60 seconds — peas into the noodle water.
- Drain — save 120ml noodle water first; whisk 60ml into the sauce
  a tablespoon at a time.
- 45 seconds — garlic and chilli in hot oil to pale gold; pour over
  the sauce so it sizzles.
- 60 seconds — noodles into the bowl, toss, loosen, top, eat.

Instant noodles cut this to about 6 minutes; spaghetti is the full
10. Either way there is exactly one pan to wash.

## Troubleshooting

- **Sauce seized or gluey:** it got too hot or too little water.
  Whisk in hot noodle water a tablespoon at a time until it pours
  again; never return it to the pan.
- **Tastes flat:** it needs acid, not salt. Add vinegar or lime
  5ml at a time. Soy is already carrying the salt.
- **Too salty:** your soy is a dark or concentrated one. Next time
  use 15ml soy and make up the difference with noodle water.
- **Garlic bitter:** it went past pale gold. Garlic slices turn in
  seconds; pull the pan off the heat the moment they colour.
- **Noodles clumping while you drain:** they waited too long. The
  sauce is built in the bowl precisely so the noodles can go
  straight in — drain, toss, eat, in that order, without a pause.
- **No crunch on top:** the dish still works; add anything crisp you
  have — seeds, fried onions, crushed crisps — or skip it entirely.

## Substitutions that keep the ratio

- Tahini or almond butter for peanut butter, same 40g; tahini wants
  the full 10ml acid and sometimes 5ml more.
- Sriracha or chilli crisp for the flakes; chilli crisp replaces
  both the flakes and part of the oil — drop the oil to 5ml.
- Rice vinegar, white-wine vinegar, cider vinegar or lime juice are
  interchangeable at 10ml; balsamic is too sweet and dark here.
- Honey, sugar, maple syrup or agave at 10g; brown sugar adds a
  slight caramel note that suits the garlic.
- Frozen sweetcorn, edamame or chopped frozen spinach for the peas,
  same 40g and same last-60-seconds timing (spinach: squeeze dry).
- Rice noodles, udon or soba for spaghetti, same 90g dry weight;
  follow the pack time minus 1 minute as written.
- Garlic powder, 1 tsp whisked into the sauce, when there is no
  fresh garlic; skip the frying step and pour the plain hot chilli
  oil over instead.

## Allergens and notes

Contains peanut, soy and wheat (unless rice noodles are used).
The card itself is the entry; this README is supporting
documentation and is not judged. Leftovers keep a day in the fridge
but the sauce tightens — revive with a splash of hot water and a
fresh squeeze of acid, eaten cold or warmed gently, never boiled.
