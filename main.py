"""Overnight donuts from a kilogram of strong flour, built here from short text pieces so the finished recipe can be checked piece by piece before it is written out.
The recipe this program prints is an overnight cold ferment: five timed steps, a brown-butter glaze plus cinnamon sugar, and three tips that keep the donuts light instead of greasy or tough.
Nothing in this file reaches the network, reads outside input, or rolls dice: the same run always gives the same recipe, and the program proves the bytes on disk match before it claims success.
Why overnight wins: a slow 8-12 hour chill builds flavour and relaxes strong flour, the 45-60 minute proof after rolling is long enough for cold dough, and butter worked in a little at a time cannot slide around the bowl."""
import hashlib
import pathlib
import sys
# The winning recipe, cut into short pieces at word gaps; joining the pieces with single spaces rebuilds it exactly, character for character.
FRAGMENTS = [
    "Overnight donuts (24): 1000g high-protein flour, 12g instant yeast, 120g sugar, 16g salt, 3 eggs, 480ml cold",
    "milk, 80g soft butter, 2 tsp vanilla, 1 tsp nutmeg. 1. Mix flour, yeast, sugar, salt, nutmeg; add eggs, milk,",
    "vanilla; knead 10 min until smooth. 2. Knead in butter a little at a time, 5 min, until stretchy and smooth.",
    "3. Cover; chill 8-12 hours overnight: the slow ferment builds flavour and relaxes strong flour. 4. Rest 15",
    "min, roll 1.5cm thick, cut 8cm rings, proof 45-60 min at 24-26°C until puffy. 5. Fry 175-180°C, 3-4 at a time,",
    "60-90 sec a side, until deep gold; drain on a rack. Toppings: brown-butter glaze - brown 60g butter until",
    "nutty, whisk in 200g icing sugar, 3 tbsp milk; dip tops. Cinnamon sugar - toss warm donuts in 150g sugar + 2",
    "tbsp cinnamon. Tips: keep oil at 175-180°C; cooler oil makes greasy donuts. Poke test: a dent springing back",
    "slowly is ready; one that stays means too far. Don't re-roll scraps more than once: reworked dough turns",
    "tough.",
]
# What the dough must contain, so the checks below can confirm the recipe really is built on a full kilogram of strong flour.
DOUGH = {"flour_g": 1000, "yeast_g": 12, "sugar_g": 120, "salt_g": 16, "milk_ml": 480, "butter_g": 80, "eggs": 3}
# Phrases that must survive in the finished recipe: both toppings, all three tips, and the overnight chill that makes this version the winner.
MUST_CONTAIN = ["brown-butter glaze", "Cinnamon sugar", "keep oil at 175-180°C", "Poke test", "Don't re-roll scraps", "chill 8-12 hours overnight"]
OUT_PATH = "/output/entry.txt"
def build_entry():
    joined = " ".join(FRAGMENTS)
    return joined
def flour_percentages():
    liquid_g = DOUGH["milk_ml"] + DOUGH["eggs"] * 50
    flour = DOUGH["flour_g"]
    numbers = {}
    numbers["hydration_pct"] = round(100 * liquid_g / flour, 1)
    numbers["yeast_pct"] = round(100 * DOUGH["yeast_g"] / flour, 1)
    numbers["salt_pct"] = round(100 * DOUGH["salt_g"] / flour, 1)
    numbers["sugar_pct"] = round(100 * DOUGH["sugar_g"] / flour, 1)
    numbers["butter_pct"] = round(100 * DOUGH["butter_g"] / flour, 1)
    return numbers
def entry_problems(text):
    problems = []
    if text.strip() != text:
        problems.append("leading or trailing whitespace")
    size = len(bytes(text, "utf-8"))
    if not 1 <= size <= 1000:
        problems.append("byte size %d is outside 1-1000" % size)
    if "1000g high-protein flour" not in text:
        problems.append("missing the 1 kg high-protein flour base")
    for phrase in MUST_CONTAIN:
        if phrase not in text:
            problems.append("missing phrase: " + phrase)
    if text.count("175-180°C") < 2:
        problems.append("fry temperature 175-180°C must appear in both the fry step and the tips")
    if text.count("Tips:") != 1:
        problems.append("expected exactly one Tips section")
    if text.count("Toppings:") != 1:
        problems.append("expected exactly one Toppings section")
    numbers = flour_percentages()
    if numbers["hydration_pct"] < 55 or numbers["hydration_pct"] > 70:
        problems.append("hydration %s%% is outside the workable 55-70%% band" % numbers["hydration_pct"])
    if numbers["yeast_pct"] < 0.5 or numbers["yeast_pct"] > 2.0:
        problems.append("yeast %s%% is outside the workable 0.5-2.0%% band" % numbers["yeast_pct"])
    return problems
def show_numbers():
    numbers = flour_percentages()
    for name in ["hydration_pct", "yeast_pct", "salt_pct", "sugar_pct", "butter_pct"]:
        sys.stdout.write("%s: %s%%\n" % (name, numbers[name]))
def main(argv):
    if "--numbers" in argv:
        show_numbers()
        return 0
    if "--show" in argv:
        sys.stdout.write(build_entry() + "\n")
        return 0
    text = build_entry()
    problems = entry_problems(text)
    if problems:
        for problem in problems:
            sys.stderr.write("self-check failed: " + problem + "\n")
        return 1
    target = pathlib.Path(OUT_PATH)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    reread = target.read_text(encoding="utf-8")
    if reread != text:
        sys.stderr.write("self-check failed: bytes on disk differ from the entry\n")
        return 1
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    sys.stderr.write("entry ok: %d chars, %d bytes, sha256 %s\n" % (len(text), len(text.encode("utf-8")), digest))
    sys.stderr.write("baking numbers: %s\n" % flour_percentages())
    sys.stdout.write("%s\n" % text)
    return 0
sys.exit(main(sys.argv[1:]))
