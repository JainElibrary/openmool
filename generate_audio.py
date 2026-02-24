"""
generate_audio.py — OpenMool
Generates audio files for chapter vocabulary and example sentences
using AI4Bharat's Indic-TTS (https://github.com/AI4Bharat/Indic-TTS)

Usage:
    python scripts/generate_audio.py --book 1 --chapter 1
    python scripts/generate_audio.py --all

Prerequisites:
    pip install requests pyyaml

Setup Indic-TTS:
    Follow instructions at https://github.com/AI4Bharat/Indic-TTS
    Or use the hosted API (if available) by setting INDIC_TTS_API_URL
"""

import argparse
import os
import re
import yaml
import requests
from pathlib import Path

# Config — update if self-hosting Indic-TTS
INDIC_TTS_API_URL = os.getenv("INDIC_TTS_API_URL", "http://localhost:5000/synthesize")
LANGUAGE = "hi"  # Hindi
SPEAKER = "male"  # or "female"
OUTPUT_DIR = Path("audio")


def extract_vocab_from_chapter(chapter_path: Path) -> list[dict]:
    """
    Parse a chapter Markdown file and extract Hindi words/sentences
    marked for audio generation (lines containing Devanagari text in tables).
    """
    vocab = []
    with open(chapter_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Extract rows from Markdown tables containing Devanagari
    devanagari_pattern = re.compile(r'[\u0900-\u097F]+')
    for line in content.split('\n'):
        if '|' in line:
            cells = [c.strip() for c in line.split('|') if c.strip()]
            for cell in cells:
                if devanagari_pattern.search(cell):
                    vocab.append({"text": cell, "source": str(chapter_path)})

    return vocab


def synthesize_audio(text: str, output_path: Path) -> bool:
    """Call Indic-TTS API to synthesize a Hindi text string."""
    try:
        response = requests.post(
            INDIC_TTS_API_URL,
            json={"text": text, "lang": LANGUAGE, "speaker": SPEAKER},
            timeout=30
        )
        if response.status_code == 200:
            output_path.parent.mkdir(parents=True, exist_ok=True)
            with open(output_path, "wb") as f:
                f.write(response.content)
            print(f"  ✅ Generated: {output_path}")
            return True
        else:
            print(f"  ❌ Failed ({response.status_code}): {text[:30]}")
            return False
    except requests.exceptions.ConnectionError:
        print("  ⚠️  Indic-TTS server not reachable. Set INDIC_TTS_API_URL.")
        return False


def process_chapter(book_num: int, chapter_num: int):
    book_dirs = sorted(Path(".").glob(f"book-{book_num:02d}-*"))
    if not book_dirs:
        print(f"Book {book_num} directory not found.")
        return

    book_dir = book_dirs[0]
    chapter_files = sorted(book_dir.glob(f"chapters/ch-{chapter_num:02d}-*.md"))
    if not chapter_files:
        print(f"Chapter {chapter_num} not found in {book_dir}")
        return

    chapter_path = chapter_files[0]
    print(f"\n📖 Processing: {chapter_path}")

    vocab = extract_vocab_from_chapter(chapter_path)
    print(f"   Found {len(vocab)} Hindi text items")

    audio_dir = OUTPUT_DIR / f"book-{book_num:02d}" / f"ch-{chapter_num:02d}"
    for i, item in enumerate(vocab, 1):
        filename = f"{i:03d}.mp3"
        output_path = audio_dir / filename
        synthesize_audio(item["text"], output_path)


def process_all():
    for book_dir in sorted(Path(".").glob("book-*")):
        book_num = int(book_dir.name.split("-")[1])
        for chapter_file in sorted(book_dir.glob("chapters/ch-*.md")):
            chapter_num = int(chapter_file.name.split("-")[1])
            process_chapter(book_num, chapter_num)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate Hindi audio for curriculum chapters")
    parser.add_argument("--book", type=int, help="Book number (1-7)")
    parser.add_argument("--chapter", type=int, help="Chapter number")
    parser.add_argument("--all", action="store_true", help="Process all books and chapters")
    args = parser.parse_args()

    if args.all:
        process_all()
    elif args.book and args.chapter:
        process_chapter(args.book, args.chapter)
    else:
        parser.print_help()
