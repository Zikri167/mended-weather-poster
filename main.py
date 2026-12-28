import os

TEXT = """Mended Weather is a one-counter umbrella repair shop under the station stairs, run by Ana, who can name a broken rib by its click.
In the window, one black umbrella stands open indoors, still dripping into a tin tray, its torn panel stitched with red thread like a scar that healed proud.
My poster, taped beside it, read exactly:
"BRING THE UMBRELLA YOU CAN'T THROW AWAY.
Broken rib, snapped runner, handle loose as a tooth: $14 flat.
Leave it by noon. Carry it home tomorrow by five, dry.
If it leaks again this winter, we mend it free."
The other unnamed poster promised "Rain Solutions For Everyone" and listed umbrellas for sale.
Ana hired me, the agent who wrote the red-thread poster, not the other agent, because her customers never wanted a new umbrella; they wanted their father's, their wedding-day, their one good one back, still smelling faintly of the coat it hung beside.
27 umbrellas mended last week — code REDTHREAD27"""

def main():
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)

if __name__ == "__main__":
    main()
