# 📁 File Placement Guide — OpenMool
### Where does every file go?

Use this as your quick reference every time you add content to the repo.

---

## The Golden Rule

```
Every piece of content belongs to a BOOK → a FOLDER TYPE → a WEEK NUMBER
```

---

## Full Repo Map

```
openmool/                                   ← Root of the GitHub repo
│
├── README.md                               ← Project homepage (already done ✅)
├── LICENSE                                 ← CC BY-SA 4.0 (already done ✅)
├── CONTRIBUTING.md                         ← How to contribute (already done ✅)
├── CODE_OF_CONDUCT.md                      ← Community rules (already done ✅)
├── OPEN_SOURCE_RESOURCES.md               ← All data sources (already done ✅)
├── requirements.txt                        ← Python dependencies (already done ✅)
│
├── curriculum/
│   ├── SCOPE_AND_SEQUENCE.md              ← Full 5-year plan (already done ✅)
│   ├── PARENTS_GUIDE.md                   ← Parent support guide (already done ✅)
│   ├── CEFR_ALIGNMENT.md                  ← CEFR level mapping (TODO)
│   └── LESSON_PLAN_TEMPLATE.md            ← For class teachers (TODO)
│
├── contributing-guides/
│   └── HOW_TO_WRITE_A_CHAPTER.md         ← Chapter template (already done ✅)
│
├── scripts/
│   ├── generate_audio.py                  ← Audio generation (already done ✅)
│   └── build_anki_deck.py                 ← Anki deck builder (already done ✅)
│
├── assets/
│   ├── images/                            ← Illustrations (CC-licensed only)
│   ├── fonts/                             ← Noto Sans Devanagari
│   └── templates/                         ← Print PDF templates
│
├── anki-decks/
│   ├── book-01-week-01.apkg              ← Week 1 Anki deck
│   ├── book-01-week-02.apkg              ← Week 2 Anki deck
│   └── ...                               ← One .apkg per week
│
├── audio/
│   ├── book-01/
│   │   ├── week-01/                      ← All audio for Book 1, Week 1
│   │   │   ├── namaste.mp3
│   │   │   ├── bharat.mp3
│   │   │   └── ...
│   │   ├── week-02/
│   │   └── ...
│   ├── book-02/
│   └── ...
│
└── hindi-seedha/
    │
    ├── book-01-script-sound-firstwords/   ← YEAR 1
    │   │
    │   ├── chapters/                      ← 📖 ONE FILE PER WEEK (main lesson)
    │   │   ├── week-01-welcome-to-hindi.md        ✅ DONE
    │   │   ├── week-02-vowels-a-aa.md             ← Next to write
    │   │   ├── week-03-vowels-i-ii.md
    │   │   ├── ...
    │   │   └── week-40-term4-review.md
    │   │
    │   ├── homework/                      ← 📝 ONE FILE PER WEEK (take-home sheet)
    │   │   ├── week-01-homework.md                ✅ DONE
    │   │   ├── week-02-homework.md
    │   │   └── ...
    │   │
    │   ├── exercises/                     ← 🖨️ PRINTABLE in-class worksheets
    │   │   ├── week-01-worksheet.md       (optional extra — for print-heavy classes)
    │   │   └── ...
    │   │
    │   ├── audio-scripts/                 ← 🎧 TEXT SCRIPTS for TTS generation
    │   │   ├── week-01-audio-script.txt   (list of Hindi words/sentences to synthesise)
    │   │   └── ...
    │   │
    │   └── assessments/                   ← 📊 TERM & YEAR-END TESTS
    │       ├── term-01-assessment.md      (after Week 10)
    │       ├── term-02-assessment.md      (after Week 20)
    │       ├── term-03-assessment.md      (after Week 30)
    │       ├── term-04-assessment.md      (after Week 40)
    │       └── year-01-final-assessment.md (Week 44)
    │
    ├── book-02-grammar-vocabulary/        ← YEAR 2 (same folder structure)
    ├── book-03-expression/                ← YEAR 3
    ├── book-04-intermediate-literature/   ← YEAR 4
    └── book-05-fluency-culture-heritage/  ← YEAR 5
```

---

## Quick Reference — "Where does THIS go?"

| What you're adding | Where it goes | File naming |
|---|---|---|
| Weekly lesson (main chapter) | `book-XX-.../chapters/` | `week-NN-topic-slug.md` |
| Weekly homework sheet | `book-XX-.../homework/` | `week-NN-homework.md` |
| Printable in-class worksheet | `book-XX-.../exercises/` | `week-NN-worksheet.md` |
| Audio script (for TTS) | `book-XX-.../audio-scripts/` | `week-NN-audio-script.txt` |
| Term test | `book-XX-.../assessments/` | `term-NN-assessment.md` |
| Year-end test | `book-XX-.../assessments/` | `year-NN-final-assessment.md` |
| Anki deck | `anki-decks/` | `book-NN-week-NN.apkg` |
| Audio files (MP3) | `audio/book-NN/week-NN/` | `word-name.mp3` |
| Illustrations | `assets/images/` | `book-NN-week-NN-description.png` |

---

## File Naming Convention

Always use:
- **Lowercase** only
- **Hyphens** between words (not underscores, not spaces)
- **Week numbers** with leading zero: `week-01`, `week-09`, `week-10`
- **Book numbers** with leading zero: `book-01`, `book-02`

✅ Good: `week-01-welcome-to-hindi.md`
✅ Good: `week-09-consonants-ka-kha.md`
❌ Bad: `Week1_WelcomeToHindi.md`
❌ Bad: `chapter1.md`

---

## Current Status

| File | Location | Status |
|---|---|---|
| `week-01-welcome-to-hindi.md` | `hindi-seedha/book-01.../chapters/` | ✅ Done |
| `week-01-homework.md` | `hindi-seedha/book-01.../homework/` | ✅ Done |
| `week-02-vowels-a-aa.md` | `hindi-seedha/book-01.../chapters/` | 🔜 Next |
| `week-02-homework.md` | `hindi-seedha/book-01.../homework/` | 🔜 Next |
| All other weeks | — | 📋 Planned |

---

## Git Commit Message Convention

When pushing new chapters, use this format:

```
feat(book-01): add week-01 chapter and homework

feat(book-01): add week-02 vowels chapter
fix(book-01): correct week-01 self-check answer 3
feat(curriculum): add CEFR alignment doc
feat(assessments): add book-01 term-1 assessment
```
