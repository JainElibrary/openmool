# 🌱 OpenMool (ओपन मूल)
### *Find Your Indian Roots*

[![License: CC BY-SA 4.0](https://img.shields.io/badge/License-CC%20BY--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-sa/4.0/)
[![Contributions Welcome](https://img.shields.io/badge/contributions-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Built with Open Source](https://img.shields.io/badge/built%20with-open%20source-blue.svg)](#open-source-resources)

---

> **"मूल से जुड़ो, आगे बढ़ो।"**
> *"Connect to your roots, grow forward."*

**OpenMool** is a free, open-source curriculum helping diaspora Indian children — born and raised in the US, UK, Singapore, Dubai, and Australia — discover their cultural and linguistic heritage. With English as their first language, these children deserve a joyful, structured, and community-built path back to their roots.

The curriculum currently covers **Hindi** and will expand to **Gujarati**, **Marathi**, **Sanskrit**, and **Vedic Maths**.

Every lesson, exercise, audio script, and Anki deck is built from publicly available, openly licensed resources — and released under **CC BY-SA 4.0** so teachers, parents, and communities worldwide can freely use and adapt it.

---

## 📚 Curriculum Subjects

| Subject | Repo | Status | Level |
|---|---|---|---|
| 🇮🇳 **Hindi** | `hindi-seedha` | 🚧 In Progress | Pre-A1 → B2 |
| 🟠 **Gujarati** | `gujarati-seedha` | 📋 Planned | — |
| 🟣 **Marathi** | `marathi-seedha` | 📋 Planned | — |
| 🕉️ **Sanskrit** | `sanskrit-pravesh` | 📋 Planned | — |
| 🔢 **Vedic Maths** | `vedic-maths` | 📋 Planned | — |

---

## 📖 Hindi Seedha — 7-Book Series

The flagship curriculum. Designed for children aged **6–14**, studying **2–3 hours per week over 45 weeks** (one school year).

| # | Book Title | Hindi Title | Level | Weeks | Hours |
|---|---|---|---|---|---|
| 1 | **Script & Sound** | लिपि और ध्वनि | Pre-A1 | 1–6 | ~15 hrs |
| 2 | **First Words** | पहले शब्द | A1 | 7–13 | ~18 hrs |
| 3 | **Grammar Foundations** | व्याकरण की नींव | A1–A2 | 14–20 | ~18 hrs |
| 4 | **Reading & Listening** | पढ़ना और सुनना | A2 | 21–27 | ~18 hrs |
| 5 | **Speaking & Writing** | बोलना और लिखना | A2–B1 | 28–33 | ~15 hrs |
| 6 | **Intermediate Hindi** | मध्यवर्ती हिंदी | B1–B2 | 34–40 | ~18 hrs |
| 7 | **Fluency & Culture** | प्रवाह और संस्कृति | B2 | 41–45 | ~12 hrs |

**Total: 45 weeks · ~114 hours · Pre-A1 → B2**

---

## 🧒 Who Is This For?

- **Children aged 6–14** growing up in English-speaking countries (US, UK, Singapore, Dubai, Australia)
- **Heritage language learners** — Indian by family, English by upbringing
- **Parents** who want to pass on their cultural roots but need a structured, ready-to-use resource
- **Community schools and Saturday classes** — fully structured with lesson plans
- **Self-study** — every book works independently with answer keys and self-assessments

---

## 🏗️ Repository Structure

```
openmool/
│
├── 📁 hindi-seedha/                    # Hindi: 7-book curriculum
│   ├── book-01-script-and-sound/       # Pre-A1: Devanagari script & phonics
│   │   ├── chapters/                   # Chapter markdown files
│   │   ├── exercises/                  # Printable worksheets
│   │   ├── audio-scripts/              # Scripts for TTS audio generation
│   │   └── assessments/               # End-of-book tests
│   ├── book-02-first-words/
│   ├── book-03-grammar-foundations/
│   ├── book-04-reading-and-listening/
│   ├── book-05-speaking-and-writing/
│   ├── book-06-intermediate-hindi/
│   └── book-07-fluency-and-culture/
│
├── 📁 anki-decks/                      # Anki flashcard decks (.apkg)
├── 📁 audio/                           # Generated audio (via AI4Bharat Indic-TTS)
│
├── 📁 scripts/                         # Python utilities
│   ├── generate_audio.py              # Audio generation via Indic-TTS
│   ├── build_anki_deck.py             # Build .apkg decks from chapter vocab
│   ├── frequency_vocab.py             # Hindi word frequency from IndicNLP
│   └── transliterate.py              # Devanagari ↔ Roman conversion
│
├── 📁 assets/
│   ├── images/                        # CC-licensed illustrations
│   ├── fonts/                         # Noto Sans Devanagari (OFL)
│   └── templates/                     # LaTeX/print PDF templates
│
├── 📁 curriculum/
│   ├── SCOPE_AND_SEQUENCE.md          # Full 45-week week-by-week plan
│   ├── CEFR_ALIGNMENT.md              # CEFR A1–B2 mapping
│   ├── LESSON_PLAN_TEMPLATE.md        # For teachers and community schools
│   └── PARENTS_GUIDE.md              # Supporting your child at home
│
├── 📁 contributing-guides/
│   ├── HOW_TO_WRITE_A_CHAPTER.md
│   ├── HOW_TO_ADD_AUDIO.md
│   └── HOW_TO_BUILD_ANKI_DECK.md
│
├── CONTRIBUTING.md
├── OPEN_SOURCE_RESOURCES.md
├── CODE_OF_CONDUCT.md
└── LICENSE                            # CC BY-SA 4.0
```

---

## 📖 How Each Chapter Works

Every chapter across all books follows the same **4-stage learning arc**:

```
┌─────────────────────────────────────────────────────┐
│  STAGE 1: ENCOUNTER  🌱  (~20 min)                  │
│  A story, image, or dialogue introduces new content  │
├─────────────────────────────────────────────────────┤
│  STAGE 2: UNDERSTAND  🔍  (~25 min)                 │
│  Clear explanation with examples and pattern tables  │
├─────────────────────────────────────────────────────┤
│  STAGE 3: PRACTICE  ✏️  (~30 min)                   │
│  Guided exercises, matching, fill-in-the-blank       │
├─────────────────────────────────────────────────────┤
│  STAGE 4: PRODUCE  🌟  (~15 min)                    │
│  Free creative task — draw, speak, write, perform    │
└─────────────────────────────────────────────────────┘
```

**Every chapter also includes:**
- 🎧 Audio companion (via [AI4Bharat Indic-TTS](https://github.com/AI4Bharat/Indic-TTS))
- 🃏 Anki flashcard deck
- 🖨️ Printable worksheet PDF
- ✅ 5-question self-check with answer key
- 🏠 Family Activity — something fun to do with parents or grandparents at home

---

## 🔧 Open-Source Resources Used

| Resource | Purpose | License |
|---|---|---|
| [AI4Bharat Indic-TTS](https://github.com/AI4Bharat/Indic-TTS) | Audio generation | MIT |
| [AI4Bharat IndicNLP](https://github.com/AI4Bharat/indicnlp_catalog) | Vocabulary & corpora | CC/MIT |
| [indic_nlp_library](https://github.com/anoopkunchukuttan/indic_nlp_library) | Script processing | MIT |
| [Wikibooks Hindi](https://en.wikibooks.org/wiki/Hindi) | Grammar structure | CC BY-SA |
| [Hindi Wikisource](https://hi.wikisource.org) | Literary texts | PD / CC |
| [Tatoeba Hindi](https://tatoeba.org) | Example sentences | CC BY 2.0 |
| [Mozilla Common Voice](https://commonvoice.mozilla.org/hi) | Pronunciation reference | CC0 |
| [Noto Sans Devanagari](https://fonts.google.com/noto) | Typography | OFL |
| [Platts Dictionary](https://dsal.uchicago.edu/dictionaries/platts/) | Word definitions | Public Domain |

Full list in [OPEN_SOURCE_RESOURCES.md](OPEN_SOURCE_RESOURCES.md).

---

## 🚀 Getting Started

### For Learners, Parents & Teachers
Navigate to `hindi-seedha/book-01-script-and-sound/` and open the first chapter. PDFs are available in [Releases](https://github.com/JainElibrary/openmool/releases).

### For Contributors
```bash
# Clone the repo
git clone https://github.com/JainElibrary/openmool.git
cd openmool

# Install Python dependencies
pip install -r requirements.txt

# Generate audio for a chapter
python scripts/generate_audio.py --book 1 --chapter 1

# Build an Anki deck
python scripts/build_anki_deck.py --book 1
```

See [CONTRIBUTING.md](CONTRIBUTING.md) to get involved.

---

## 📊 Progress Tracker

| Subject | Book | Status | Chapters Done |
|---|---|---|---|
| Hindi | Book 1: Script & Sound | 🚧 In Progress | 0 / 12 |
| Hindi | Book 2: First Words | 📋 Planned | 0 / 13 |
| Hindi | Book 3: Grammar Foundations | 📋 Planned | 0 / 13 |
| Hindi | Book 4: Reading & Listening | 📋 Planned | 0 / 13 |
| Hindi | Book 5: Speaking & Writing | 📋 Planned | 0 / 11 |
| Hindi | Book 6: Intermediate Hindi | 📋 Planned | 0 / 13 |
| Hindi | Book 7: Fluency & Culture | 📋 Planned | 0 / 9 |
| Gujarati | — | 📋 Planned | — |
| Marathi | — | 📋 Planned | — |
| Sanskrit | — | 📋 Planned | — |
| Vedic Maths | — | 📋 Planned | — |

---

## 🤝 Contributing

We warmly welcome contributions from teachers, parents, linguists, developers, and anyone who loves Indian languages and culture! You can help by writing chapters, creating illustrations, building Anki decks, recording audio, or fixing errors.

Please read [CONTRIBUTING.md](CONTRIBUTING.md) and our [Code of Conduct](CODE_OF_CONDUCT.md) before getting started.

---

## 📜 License

All original content is licensed under **Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)**.

Free to use, share, and adapt — with attribution and under the same license.

[![CC BY-SA 4.0](https://licensebuttons.net/l/by-sa/4.0/88x31.png)](https://creativecommons.org/licenses/by-sa/4.0/)

---

## 💬 Community

- 💡 **Ideas & discussion:** [GitHub Discussions](https://github.com/JainElibrary/openmool/discussions)
- 🐛 **Corrections & issues:** [GitHub Issues](https://github.com/JainElibrary/openmool/issues)

---

*Built with ❤️ for Indian children finding their roots, wherever in the world they are.*
*दुनिया में जहाँ भी हों, अपनी जड़ों से जुड़ो।*
