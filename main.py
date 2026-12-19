import os
from pathlib import Path

ENTRY = """Midnight Chickpea-Coconut Curry, Lemon Couscous
Serves 1 hungry · 15 min · one pan + one bowl
Core ratio: 2 tsp curry powder : 1 tbsp tomato paste : 200 ml coconut milk.
Need: 1 tbsp oil; 400 g chickpeas, drained; 200 ml coconut milk; 80 g frozen peas; 1/2 tsp each garlic powder, chilli flakes, fine salt; 75 g couscous; 95 ml boiling water; 1 tbsp lemon juice (or 2 tsp vinegar).
1. Couscous + boiling water + pinch of salt in a bowl; cover 5 min. (75:95 = separate grains, not porridge.)
2. Medium heat: oil, curry powder, tomato paste, garlic, chilli; fry 30 sec until brick-red. Blooming is the flavour.
3. Chickpeas + coconut milk in; simmer 6 min. Mash 1/4 of chickpeas against the pan: sauce thickens, no flour/cream.
4. Peas + rest of salt; 2 min more. Off heat, stir in lemon.
5. Fork-fluff couscous, spoon curry over.
Pro tip: flat? Add acid before salt. 1 tsp more lemon lifts coconut fat faster than seasoning; never boil after lemon."""


def destinations():
    paths = []
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        paths.append(Path(entry_out) / "entry.txt")
    paths.append(Path("/output/entry.txt"))
    paths.append(Path("entry.txt"))
    seen = set()
    unique = []
    for path in paths:
        key = str(path)
        if key not in seen:
            seen.add(key)
            unique.append(path)
    return unique


def main():
    for path in destinations():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(ENTRY + "\n", encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    main()
