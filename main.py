import os


ENTRY = (
    "HOOK 0-2s: alarm 06:00, $12→$18; VO 'AI farmed all night — win?' "
    "LOOP '03:30 broke it.' CAPS word-by-word Montserrat low, $/time yellow=money. "
    "BEATS 02:00 +$2, 03:30 -$4 REHOOK 'sold!', 05:00 +$8→$18, "
    "END 'farm tomorrow?' TOOLS GPT+ElevenLabs 1.0x+CapCut 9:16. Series: same alarm."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
