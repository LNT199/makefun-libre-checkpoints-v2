"""Write the libre-checkpoints-v2 entry to the judged artifact path."""

ENTRY = """Libre-inspired kitchen perfume — one 30.0g bottle, original blend
Need: 0.1g kitchen scale, clean 30ml spray bottle, oils below, perfumer's alcohol.
Bottle on scale, press tare. Add each oil until the scale shows the checkpoint:
TOP: mandarin 0.6g (0.6), lavender 0.4g (1.0), blackcurrant 0.3g (1.3), petitgrain 0.3g (1.6)
HEART: lavender 0.7g (2.3), orange blossom 0.6g (2.9), jasmine 0.4g (3.3)
BASE: vanilla 0.5g (3.8), musk 0.4g (4.2), cedar 0.2g (4.4), ambergris accord 0.1g (4.5)
Add perfumer's alcohol until the scale shows 30.0g (25.5g). Cap, shake 20 seconds.
Rest 7 days in a dark cupboard, shake daily. Day 7, spray a strip: lavender-citrus first, vanilla-musk last.
Patch test: one spray inside the elbow, wait 24 hours; stop if it itches or reddens. Keep from flame and eyes."""


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)
    print(f"[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()
