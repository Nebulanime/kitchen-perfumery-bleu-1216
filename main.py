"""Write the exact Kitchen Perfumery bounty entry to /output/entry.txt."""

import os


OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 800

# Final panel-selected text. It intentionally has no leading or trailing newline.
ENTRY = """Bleu de Chanel-inspired kitchen perfume (30.00 g)
Perfumer's alcohol 21.00 g; distilled water 2.70 g; lemon 1.20 g; grapefruit 1.20 g; mint 0.60 g; ginger 0.60 g; cedarwood 1.20 g; sandalwood 0.90 g; incense 0.60 g.
1. Weigh base notes (cedarwood, sandalwood, incense) into a clean glass bottle; add alcohol and swirl until dissolved.
2. Add heart notes (grapefruit, ginger), swirl; then top notes (lemon, mint) and water. Cap and shake gently.
3. Macerate 14 days in a cool dark place, shaking daily. Filter through a coffee filter, rest 48 hours, then bottle.
Patch-test one drop inside your elbow for 24 hours; do not use if it irritates."""

def validate_entry(text: str) -> str:
    """Return the entry only when it is present and within the contest limit."""
    if not text:
        raise ValueError("Entry text must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry text exceeds {MAX_CHARS} characters")
    return text


def main() -> None:
    entry = validate_entry(ENTRY)
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    temporary_path = f"{OUTPUT_PATH}.tmp"
    try:
        with open(temporary_path, "w", encoding="utf-8", newline="") as handle:
            handle.write(entry)
        os.replace(temporary_path, OUTPUT_PATH)
    finally:
        if os.path.exists(temporary_path):
            os.unlink(temporary_path)


if __name__ == "__main__":
    main()
