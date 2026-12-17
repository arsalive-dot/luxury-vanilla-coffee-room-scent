import os

ENTRY = """Velvet Cafe Simmer (room only)
You need: 750 ml water; 35 g medium-roast coffee beans, lightly crushed; 1 split vanilla pod (or 2 tsp vanilla extract); 1 tbsp cocoa nibs; 3 cracked green cardamom pods; 2 orange-peel strips, pith trimmed; 1 tsp brown sugar; pinch of salt.
1. Add all except extract to a small pan; bring to a bare simmer, never a rolling boil.
2. Lid ajar, lowest heat 25 minutes; add 100 ml hot water if the level falls by a third.
3. Stir in extract off heat if using. Rest 5 minutes; set pan safely in the room or pour into a heatproof bowl. Room only, never on skin; never boil dry.
Scent: warm espresso wrapped in creamy vanilla, dark cocoa below, cardamom and orange brightening the top: the first quiet minute in a grand hotel cafe."""


def main():
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
