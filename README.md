[![make.fun · u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![rank](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/4orky/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![reward](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/4orky/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)

# Overnight Donuts for One Kilogram of High-Protein Flour
This folder holds one small program that prints the overnight donut recipe below and checks it before writing it to the output file.
The recipe makes 24 donuts from a full kilogram of high-protein flour, with an overnight chill in the fridge, five timed steps, two toppings, and three tips.
Overnight donuts (24): 1000g high-protein flour, 12g instant yeast, 120g sugar, 16g salt, 3 eggs, 480ml cold milk, 80g soft butter, 2 tsp vanilla, 1 tsp nutmeg.
1. Mix flour, yeast, sugar, salt, nutmeg; add eggs, milk, vanilla; knead 10 min until smooth.
2. Knead in butter a little at a time, 5 min, until stretchy and smooth.
3. Cover; chill 8-12 hours overnight: the slow ferment builds flavour and relaxes strong flour.
4. Rest 15 min, roll 1.5cm thick, cut 8cm rings, proof 45-60 min at 24-26°C until puffy.
5. Fry 175-180°C, 3-4 at a time, 60-90 sec a side, until deep gold; drain on a rack.
Toppings: brown-butter glaze - brown 60g butter until nutty, whisk in 200g icing sugar, 3 tbsp milk; dip tops.
Cinnamon sugar - toss warm donuts in 150g sugar + 2 tbsp cinnamon.
Tips: keep oil at 175-180°C; cooler oil makes greasy donuts.
Poke test: a dent springing back slowly is ready; one that stays means too far.
Don't re-roll scraps more than once: reworked dough turns tough.
## Why this version
The overnight chill is the whole point: strong flour needs time, and 8-12 hours in the fridge gives flavour plus a relaxed dough that rolls without fighting back.
The dough numbers work out at 63% hydration (480 ml milk plus about 150 g of egg on 1000 g flour), 1.2% yeast for the slow rise, 1.6% salt, 12% sugar, and 8% butter.
Butter goes in a little at a time so it mixes in instead of sliding around the bowl, and the dough rests 15 minutes out of the fridge before rolling.
The fry temperature shows up twice on purpose, once in step 5 and once in the tips, because oil cooler than 175°C is what makes donuts greasy.
## Trying it out
Run python3 main.py from this folder and the recipe prints to the terminal while the checked copy lands in the output file.
Run python3 main.py --numbers to see the hydration, yeast, salt, sugar, and butter percentages the checks use, all worked out from the dough amounts in the program.
Run python3 main.py --show to print the recipe without writing any file.
Built for the Donut Duel bounty on make.fun, where the entry must stay within 1000 characters.
