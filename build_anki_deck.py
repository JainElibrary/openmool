"""
build_anki_deck.py — OpenMool
Builds Anki flashcard decks (.apkg) from chapter vocabulary tables.

Usage:
    python scripts/build_anki_deck.py --book 1
    python scripts/build_anki_deck.py --all

Prerequisites:
    pip install genanki

About genanki: https://github.com/kerrickstaley/genanki (MIT License)
"""

import argparse
import re
import random
from pathlib import Path

try:
    import genanki
except ImportError:
    print("Install genanki: pip install genanki")
    exit(1)

OUTPUT_DIR = Path("anki-decks")

# Card template — shows Hindi on front, English + example on back
CARD_TEMPLATE = genanki.Model(
    1607392319,  # Fixed model ID
    "OpenMool",
    fields=[
        {"name": "Hindi"},
        {"name": "Transliteration"},
        {"name": "English"},
        {"name": "Example (Hindi)"},
        {"name": "Example (English)"},
    ],
    templates=[
        {
            "name": "Hindi → English",
            "qfmt": """
                <div style='font-family: "Noto Sans Devanagari", serif; font-size: 48px; text-align: center; padding: 20px;'>
                    {{Hindi}}
                </div>
                <div style='font-size: 18px; color: #888; text-align: center;'>{{Transliteration}}</div>
            """,
            "afmt": """
                {{FrontSide}}
                <hr>
                <div style='font-size: 28px; text-align: center; color: #2c5f2e;'>{{English}}</div>
                <br>
                <div style='font-size: 16px; color: #555; text-align: center;'>
                    <em>{{Example (Hindi)}}</em><br>
                    {{Example (English)}}
                </div>
            """,
        },
        {
            "name": "English → Hindi",
            "qfmt": """
                <div style='font-size: 36px; text-align: center; padding: 20px;'>{{English}}</div>
            """,
            "afmt": """
                {{FrontSide}}
                <hr>
                <div style='font-family: "Noto Sans Devanagari", serif; font-size: 48px; text-align: center; color: #2c5f2e;'>
                    {{Hindi}}
                </div>
                <div style='font-size: 18px; color: #888; text-align: center;'>{{Transliteration}}</div>
            """,
        },
    ],
)


def parse_vocab_table(content: str) -> list[dict]:
    """Extract vocabulary rows from chapter Markdown tables."""
    vocab = []
    devanagari = re.compile(r'[\u0900-\u097F]+')
    lines = content.split('\n')

    for i, line in enumerate(lines):
        if '|' not in line:
            continue
        cells = [c.strip() for c in line.split('|') if c.strip()]
        # Look for rows with at least 4 cells where one contains Devanagari
        if len(cells) >= 4 and any(devanagari.search(c) for c in cells):
            # Try to identify: Hindi | Transliteration | English | Example
            hindi_cell = next((c for c in cells if devanagari.search(c)), "")
            if hindi_cell:
                vocab.append({
                    "hindi": cells[1] if len(cells) > 1 else "",
                    "transliteration": cells[2] if len(cells) > 2 else "",
                    "english": cells[3] if len(cells) > 3 else "",
                    "example_hindi": cells[4] if len(cells) > 4 else "",
                    "example_english": cells[5] if len(cells) > 5 else "",
                })
    return vocab


def build_deck_for_book(book_num: int):
    book_dirs = sorted(Path(".").glob(f"book-{book_num:02d}-*"))
    if not book_dirs:
        print(f"Book {book_num} directory not found.")
        return

    book_dir = book_dirs[0]
    book_name = book_dir.name.replace("-", " ").title()
    deck_id = random.randrange(1 << 30, 1 << 31)
    deck = genanki.Deck(deck_id, f"OpenMool :: {book_name}")

    total_cards = 0
    for chapter_file in sorted(book_dir.glob("chapters/ch-*.md")):
        content = chapter_file.read_text(encoding="utf-8")
        vocab = parse_vocab_table(content)
        for item in vocab:
            note = genanki.Note(
                model=CARD_TEMPLATE,
                fields=[
                    item["hindi"],
                    item["transliteration"],
                    item["english"],
                    item["example_hindi"],
                    item["example_english"],
                ]
            )
            deck.add_note(note)
            total_cards += 1

    OUTPUT_DIR.mkdir(exist_ok=True)
    output_path = OUTPUT_DIR / f"book-{book_num:02d}.apkg"
    genanki.Package(deck).write_to_file(str(output_path))
    print(f"✅ Book {book_num}: {total_cards} cards → {output_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build Anki decks from OpenMool chapters")
    parser.add_argument("--book", type=int, help="Book number (1-7)")
    parser.add_argument("--all", action="store_true", help="Build decks for all books")
    args = parser.parse_args()

    if args.all:
        for i in range(1, 8):
            build_deck_for_book(i)
    elif args.book:
        build_deck_for_book(args.book)
    else:
        parser.print_help()
