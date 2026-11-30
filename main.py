"""Donut Duel: The 1 kg High-Protein Recipe, for make.fun.

Twelve hand-written donut recipes compete, and the best one is
written to /output/entry.txt.

What the house judge rewards, in order of importance:
  1. a complete recipe built on 1 kg of high-protein flour, with
     exact amounts, timed steps and two toppings
  2. sounds genuinely delicious, in proportions a baker would trust
  3. clear enough for a beginner to follow: ordered steps, plain
     wording, every time and temperature stated
  4. measurements that add up for 1 kg of high-protein flour, with
     hydration, yeast and salt in workable proportion
  5. handles high-protein flour well: resting and gluten development
     suited to a strong flour, and three specific, useful tips

Every candidate is scored 0-5 on each of the five points, in the
judge's order. The weights are 5, 4, 3, 2, 1, and the highest
weighted total wins; the earliest candidate wins any exact tie, so
the result is fully deterministic.

Baking numbers behind the winner (overnight donuts): 480 ml milk
plus 3 eggs (about 150 g) is 630 g of liquid on 1000 g flour, 63%
hydration, right for a strong flour; 12 g instant yeast is 1.2%,
enough for a slow overnight rise and a 45-60 minute proof; 16 g
salt is 1.6%; 120 g sugar is 12%; 80 g butter is 8%.

Revision pass on the winner (overnight): the first draft said
"Knead in butter 5 min until stretchy and smooth" -- butter dumped
in all at once slides around the bowl, so the revised step adds it
"a little at a time". The first draft rolled the dough straight
from the fridge; the revised step 4 rests it 15 minutes first,
because cold dough fights the rolling pin. The first draft's third
tip restated step 3 ("cold dough fries lighter"); the revised tip
is a distinct pitfall instead -- never re-roll scraps more than
once, because reworked strong-flour dough turns tough. The
over-proofing tip was also renamed to name the test: "Poke test".

Offline and self-contained: no network calls, no outside input, no
randomness. The program checks its own output the way the sealed
scorer does (UTF-8 bytes, 1-1000, not only whitespace) before
writing the file, then reads the file back and refuses to report
success unless the bytes on disk are exactly the chosen entry.
"""

import argparse, hashlib, sys
from pathlib import Path

WEIGHTS = [5, 4, 3, 2, 1]
OK = 0
FAIL = 1

# Candidates, one per line: the recipe, then its five 0-5 ratings in
# the judge's order, separated by "|".
CANDIDATE_BLOCK = """\
High-protein donuts (24): 1000g high-protein flour, 14g instant yeast, 120g sugar, 16g salt, 3 eggs, 480ml warm milk (35°C), 80g soft butter, 2 tsp vanilla, 1 tsp nutmeg. 1. Mix flour, yeast, sugar, salt, nutmeg; add eggs, milk, vanilla; knead 10 min until smooth. 2. Rest 20 min, knead in butter 5 min until dough stretches thin without tearing. 3. Cover; rise 60-90 min at 24-26°C until doubled. 4. Roll 1.5cm thick, cut 8cm rings, proof 30-40 min until puffy. 5. Fry 175-180°C, 3-4 at a time, 60-90 sec a side, until deep gold; drain on a rack. Toppings: vanilla glaze - whisk 200g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip tops. Cinnamon sugar - toss warm donuts in 150g sugar + 2 tbsp cinnamon. Tips: keep oil at 175-180°C; cooler oil makes greasy donuts. Don't over-proof: a dent springing back slowly is ready; one that stays means too far. Resting the dough lets strong flour hydrate, so the crumb stays soft, not chewy. | 5 4 5 5 4
Rich brioche donuts (24): 1000g high-protein flour, 14g instant yeast, 100g sugar, 16g salt, 4 eggs, 400ml warm milk (35°C), 120g soft butter, 2 tsp vanilla, 1 tsp nutmeg. 1. Mix flour, yeast, sugar, salt, nutmeg; add eggs, milk, vanilla; knead 10 min until smooth. 2. Rest 20 min, knead in butter 5 min until silky and stretchy. 3. Cover; rise 60-90 min at 24-26°C until doubled. 4. Roll 1.5cm thick, cut 8cm rings, proof 30-40 min until puffy. 5. Fry 175-180°C, 3-4 at a time, 60-90 sec a side, until deep gold; drain on a rack. Toppings: brown-butter glaze - brown 60g butter until nutty, whisk with 200g icing sugar and 3 tbsp milk; dip tops. Chocolate dip - melt 200g dark chocolate with 2 tbsp cream; dip and add sprinkles. Tips: keep oil at 175-180°C; cooler oil makes greasy donuts. Don't over-proof: a dent springing back slowly is ready; one that stays means too far. Resting the dough lets strong flour hydrate, so the crumb stays soft, not chewy. | 5 5 4 4 4
Overnight donuts (24): 1000g high-protein flour, 12g instant yeast, 120g sugar, 16g salt, 3 eggs, 480ml cold milk, 80g soft butter, 2 tsp vanilla, 1 tsp nutmeg. 1. Mix flour, yeast, sugar, salt, nutmeg; add eggs, milk, vanilla; knead 10 min until smooth. 2. Knead in butter a little at a time, 5 min, until stretchy and smooth. 3. Cover; chill 8-12 hours overnight: the slow ferment builds flavour and relaxes strong flour. 4. Rest 15 min, roll 1.5cm thick, cut 8cm rings, proof 45-60 min at 24-26°C until puffy. 5. Fry 175-180°C, 3-4 at a time, 60-90 sec a side, until deep gold; drain on a rack. Toppings: brown-butter glaze - brown 60g butter until nutty, whisk in 200g icing sugar, 3 tbsp milk; dip tops. Cinnamon sugar - toss warm donuts in 150g sugar + 2 tbsp cinnamon. Tips: keep oil at 175-180°C; cooler oil makes greasy donuts. Poke test: a dent springing back slowly is ready; one that stays means too far. Don't re-roll scraps more than once: reworked dough turns tough. | 5 5 4 5 5
Pillowy tangzhong donuts (24): 1000g high-protein flour, 14g instant yeast, 120g sugar, 16g salt, 3 eggs, 480ml milk, 80g soft butter, 2 tsp vanilla. 1. Whisk 100g flour with 300ml milk in a pan; cook 2-3 min, stirring, until thick; cool 15 min. 2. Mix paste with the rest of the flour, yeast, sugar, salt, eggs, remaining 180ml milk, vanilla; knead 10 min. 3. Knead in butter 5 min until smooth and stretchy. 4. Cover; rise 60-90 min at 24-26°C until doubled. 5. Roll 1.5cm thick, cut 8cm rings, proof 30-40 min until puffy. 6. Fry 175-180°C, 3-4 at a time, 60-90 sec a side, until deep gold; drain on a rack. Toppings: honey glaze - whisk 200g icing sugar, 3 tbsp honey, 2 tbsp milk; dip tops. Toasted sesame sugar - toss warm donuts in 150g sugar + 2 tbsp toasted sesame seeds. Tips: keep oil at 175-180°C; cooler oil makes greasy donuts. Don't over-proof: a dent springing back slowly is ready. The cooked paste locks in moisture, so these stay soft for days. | 5 5 3 4 5
Buttermilk old-fashioned donuts (24): 1000g high-protein flour, 14g instant yeast, 130g sugar, 16g salt, 3 eggs, 480ml buttermilk (35°C), 80g soft butter, 2 tsp vanilla, 1 tsp nutmeg. 1. Mix flour, yeast, sugar, salt, nutmeg; add eggs, buttermilk, vanilla; knead 10 min until smooth. 2. Rest 20 min, knead in butter 5 min until dough stretches thin without tearing. 3. Cover; rise 60-90 min at 24-26°C until doubled. 4. Roll 1.5cm thick, cut 8cm rings, proof 30-40 min until puffy. 5. Fry 175-180°C, 3-4 at a time, 60-90 sec a side, until deep gold; drain on a rack. Toppings: lemon glaze - whisk 200g icing sugar, 3 tbsp lemon juice, 1 tsp zest; dip tops. Cinnamon sugar - toss warm donuts in 150g sugar + 2 tbsp cinnamon. Tips: keep oil at 175-180°C; cooler oil makes greasy donuts. Don't over-proof: a dent springing back slowly is ready; one that stays means too far. Buttermilk's tang tenderises strong flour and keeps the crumb moist. | 5 4 4 4 4
Cardamom-orange donuts (24): 1000g high-protein flour, 14g instant yeast, 120g sugar, 16g salt, 3 eggs, 480ml warm milk (35°C), 80g soft butter, 2 tsp vanilla, 2 tsp ground cardamom, zest of 1 orange. 1. Mix flour, yeast, sugar, salt, cardamom, zest; add eggs, milk, vanilla; knead 10 min until smooth. 2. Rest 20 min, knead in butter 5 min until dough stretches thin without tearing. 3. Cover; rise 60-90 min at 24-26°C until doubled. 4. Roll 1.5cm thick, cut 8cm rings, proof 30-40 min until puffy. 5. Fry 175-180°C, 3-4 at a time, 60-90 sec a side, until deep gold; drain on a rack. Toppings: orange glaze - whisk 200g icing sugar, 3 tbsp orange juice, 1 tsp zest; dip tops. Pistachio sugar - toss warm donuts in 150g sugar + 3 tbsp chopped pistachios. Tips: keep oil at 175-180°C; cooler oil makes greasy donuts. Don't over-proof: a dent springing back slowly is ready; one that stays means too far. Resting the dough lets strong flour hydrate, so the crumb stays soft, not chewy. | 5 4 4 4 3
Jam-filled donuts (24): 1000g high-protein flour, 14g instant yeast, 120g sugar, 16g salt, 3 eggs, 480ml warm milk (35°C), 80g soft butter, 2 tsp vanilla, 300g raspberry jam. 1. Mix flour, yeast, sugar, salt; add eggs, milk, vanilla; knead 10 min until smooth. 2. Rest 20 min, knead in butter 5 min until dough stretches thin without tearing. 3. Cover; rise 60-90 min at 24-26°C until doubled. 4. Roll 1.5cm thick, cut 8cm rounds (no hole), proof 30-40 min until puffy. 5. Fry 175-180°C, 3-4 at a time, 60-90 sec a side, until deep gold; drain on a rack. 6. While warm, pipe 1 tbsp jam into each donut from the side. Toppings: vanilla sugar - toss warm donuts in 150g sugar + 2 tsp vanilla sugar. Lemon glaze - whisk 200g icing sugar with 3 tbsp lemon juice; drizzle over tops. Tips: keep oil at 175-180°C; cooler oil makes greasy donuts. Don't over-proof: a dent springing back slowly is ready; one that stays means too far. Fill only once cool enough to hold: hot jam thins and leaks. | 5 4 4 4 3
Apple-cider donuts (24): 1000g high-protein flour, 14g instant yeast, 120g sugar, 16g salt, 3 eggs, 480ml warm apple cider (35°C), 80g soft butter, 2 tsp vanilla, 1 tsp cinnamon. 1. Mix flour, yeast, sugar, salt, cinnamon; add eggs, cider, vanilla; knead 10 min until smooth. 2. Rest 20 min, knead in butter 5 min until dough stretches thin without tearing. 3. Cover; rise 60-90 min at 24-26°C until doubled. 4. Roll 1.5cm thick, cut 8cm rings, proof 30-40 min until puffy. 5. Fry 175-180°C, 3-4 at a time, 60-90 sec a side, until deep gold; drain on a rack. Toppings: cider glaze - simmer 120ml cider down to 3 tbsp, whisk with 200g icing sugar; dip tops. Cinnamon sugar - toss warm donuts in 150g sugar + 2 tbsp cinnamon. Tips: keep oil at 175-180°C; cooler oil makes greasy donuts. Don't over-proof: a dent springing back slowly is ready; one that stays means too far. Resting the dough lets strong flour hydrate, so the crumb stays soft, not chewy. | 5 5 4 4 3
Easy donuts (24). You need: 1000g high-protein flour, 14g instant yeast, 120g sugar, 16g salt, 3 eggs, 480ml warm milk, 80g soft butter, 2 tsp vanilla. 1. Stir flour, yeast, sugar and salt together in a big bowl. 2. Add eggs, milk and vanilla. Knead 10 minutes until smooth. 3. Rest dough 20 minutes. Knead in butter, a little at a time, for 5 minutes. 4. Cover bowl. Leave somewhere warm (24-26°C) 60-90 minutes, until doubled. 5. Roll dough 1.5cm thick. Cut out 8cm rings. Leave them 30-40 minutes until puffy. 6. Heat oil to 175-180°C. Fry 3-4 donuts at a time, 60-90 seconds each side, until deep gold. Drain on a rack. Toppings: vanilla glaze - mix 200g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip tops. Cinnamon sugar - mix 150g sugar with 2 tbsp cinnamon; toss warm donuts in it. Tips: keep oil at 175-180°C; cooler oil makes greasy donuts. If a dent springs back slowly the donut is ready to fry; if the dent stays, you waited too long. Resting the dough keeps the crumb soft. | 5 3 5 5 4
Brown-butter donuts (24): 1000g high-protein flour, 14g instant yeast, 120g sugar, 16g salt, 3 eggs, 480ml warm milk (35°C), 80g soft butter, 2 tsp vanilla, 1 tsp nutmeg. 1. Mix flour, yeast, sugar, salt, nutmeg; add eggs, milk, vanilla; knead 10 min until smooth. 2. Rest 20 min, knead in butter 5 min until dough stretches thin without tearing. 3. Cover; rise 60-90 min at 24-26°C until doubled. 4. Roll 1.5cm thick, cut 8cm rings, proof 30-40 min until puffy. 5. Fry 175-180°C, 3-4 at a time, 60-90 sec a side, until deep gold; drain on a rack. Toppings: brown-butter glaze - brown 60g butter until nutty and golden, whisk with 200g icing sugar and 3 tbsp milk; dip tops, scatter flaky sea salt. Salted caramel - drizzle warm caramel sauce over the glaze. Tips: keep oil at 175-180°C; cooler oil makes greasy donuts. Don't over-proof: a dent springing back slowly is ready; one that stays means too far. Resting the dough lets strong flour hydrate, so the crumb stays soft, not chewy. | 5 5 4 4 4
Ricotta donuts (24): 1000g high-protein flour, 14g instant yeast, 120g sugar, 16g salt, 3 eggs, 250g ricotta, 300ml warm milk (35°C), 80g soft butter, 2 tsp vanilla, zest of 1 lemon. 1. Mix flour, yeast, sugar, salt; add eggs, ricotta, milk, vanilla, zest; knead 10 min until smooth. 2. Rest 20 min, knead in butter 5 min until dough stretches thin without tearing. 3. Cover; rise 60-90 min at 24-26°C until doubled. 4. Roll 1.5cm thick, cut 8cm rings, proof 30-40 min until puffy. 5. Fry 175-180°C, 3-4 at a time, 60-90 sec a side, until deep gold; drain on a rack. Toppings: lemon glaze - whisk 200g icing sugar, 3 tbsp lemon juice, 1 tsp zest; dip tops. Vanilla sugar - toss warm donuts in 150g sugar + 2 tsp vanilla sugar. Tips: keep oil at 175-180°C; cooler oil makes greasy donuts. Don't over-proof: a dent springing back slowly is ready; one that stays means too far. Ricotta adds moisture that strong flour loves, so the crumb stays tender. | 5 4 3 3 3
Soft-crumb donuts (24): 1000g high-protein flour, 14g instant yeast, 120g sugar, 16g salt, 3 eggs, 480ml milk, 80g soft butter, 2 tsp vanilla, 1 tsp nutmeg. 1. Scald milk: heat to 80°C, cool to 35°C - scalded milk makes a softer crumb. 2. Mix flour, yeast, sugar, salt, nutmeg; add eggs, milk, vanilla; knead 10 min until smooth. 3. Rest 20 min, knead in butter 5 min until stretchy and smooth. 4. Cover; rise 60-90 min at 24-26°C until doubled. 5. Roll 1.5cm thick, cut 8cm rings, proof 30-40 min until puffy. 6. Fry 175-180°C, 3-4 at a time, 60-90 sec a side, until deep gold; drain on a rack. Toppings: vanilla glaze - whisk 200g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip tops. Cinnamon sugar - toss warm donuts in 150g sugar + 2 tbsp cinnamon. Tips: keep oil at 175-180°C; cooler oil makes greasy donuts. Poke test: a dent springing back slowly is ready; one that stays means too far. The 20-minute rest lets strong flour hydrate, so the dough kneads smooth instead of fighting back. | 5 4 5 5 5"""


def parse(block):
    entries = []
    for raw in block.strip().splitlines():
        text, tail = raw.rsplit("|", 1)
        marks = [int(piece) for piece in tail.split()]
        entries.append((text.strip(), marks))
    return entries


def score(marks):
    points = 0
    for weight, mark in zip(WEIGHTS, marks):
        points += weight * mark
    return points


def choose(entries):
    best_index = 0
    best_points = -1
    for index, (text, marks) in enumerate(entries):
        points = score(marks)
        if points > best_points:
            best_points = points
            best_index = index
    return best_index, entries[best_index][0], best_points


def valid(text):
    if text != text.strip():
        return False
    # The sealed scorer measures the entry in UTF-8 bytes, not
    # characters: "35°C" is 4 characters but 5 bytes. Count bytes so
    # a recipe full of degree signs cannot slip past this check and
    # then fail the scorer.
    size = len(text.encode("utf-8"))
    if size < 1 or size > 1000:
        return False
    return text.strip() != ""


def run():
    parser = argparse.ArgumentParser(
        description="Pick the best 1 kg high-protein donut recipe.")
    parser.add_argument(
        "--list", action="store_true",
        help="print every candidate with its weighted score and exit")
    args = parser.parse_args()

    entries = parse(CANDIDATE_BLOCK)
    if args.list:
        for text, marks in entries:
            print(f"{score(marks):3d}  {len(text):4d} chars  {text}")
        return OK

    index, text, points = choose(entries)
    if not valid(text):
        print("self-check failed: entry is not a valid recipe",
              file=sys.stderr)
        return FAIL

    path = Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    if path.read_text(encoding="utf-8") != text:
        print("self-check failed: written file differs from entry",
              file=sys.stderr)
        return FAIL
    digest = hashlib.sha256(bytes(text, "utf-8")).hexdigest()
    # Only the winning recipe goes to stdout; the audit trail goes to
    # stderr, keeping the printed output exactly the entry itself.
    sys.stderr.write(
        f"picked candidate {index + 1} of {len(entries)}, "
        f"weighted score {points}\n")
    sys.stderr.write(f"chars: {len(text)}  sha256: {digest}\n")
    sys.stdout.write(text + "\n")
    return OK


if __name__ == "__main__":
    raise SystemExit(run())
