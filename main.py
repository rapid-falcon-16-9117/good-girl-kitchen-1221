import os

TEXT = """Velvet Stiletto
Inspired by Good Girl's almond-coffee, white-floral, tonka-cacao arc — not a replica. Makes 50g.
Top (tare beaker): bitter almond oil 2g + coffee absolute 3g = 5g.
Heart (tare again): tuberose 3g + jasmine sambac 2g + orange blossom 1g = 6g.
Base (tare again): tonka bean 2g + cacao 1g + vanilla 1g = 4g.
Check: 5 + 6 + 4 = 15g concentrate + 35g perfumer's alcohol = 50g.
Use cosmetic-grade materials; obey each supplier's skin-use limit. Add base, then heart, then top; swirl 30 seconds, add alcohol, cap, shake 1 minute. Macerate 14 days dark, shaking daily for 7 days, rest 3 days, then bottle. Patch-test one drop inside the elbow for 24 hours; stop if it itches. Almond-coffee first, tuberose next, warm tonka-cacao last."""


def main():
    assert 620 <= len(TEXT) <= 760, len(TEXT)  # length self-check vs 1000-char cap
    os.umask(0o022)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
