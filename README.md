# 🌱 OpenMool (ओपन मूल)
### *Find Your Indian Roots*

[![License: CC BY-SA 4.0](https://img.shields.io/badge/License-CC%20BY--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-sa/4.0/)
[![Contributions Welcome](https://img.shields.io/badge/contributions-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Built with Open Source](https://img.shields.io/badge/built%20with-open%20source-blue.svg)](#open-source-resources)

---

> **"मूल से जुड़ो, आगे बढ़ो।"**
> *"Connect to your roots, grow forward."*

**OpenMool** is a free, open-source curriculum helping diaspora Indian children — born and raised in the US, UK, Singapore, Dubai, and Australia — discover their cultural and linguistic heritage. With English as their first language, these children deserve a joyful, structured, and community-built path back to their roots.

The curriculum covers **Hindi** as a 5-year programme and will expand to **Gujarati**, **Marathi**, **Sanskrit**, and **Vedic Maths**.

Every lesson, exercise, audio script, and Anki deck is built from publicly available, openly licensed resources — released under **CC BY-SA 4.0** for free use and adaptation by teachers, parents, and communities worldwide.

---

## 📚 Curriculum Subjects

| Subject | Repo | Status | Structure |
|---|---|---|---|
| 🇮🇳 **Hindi** | `hindi-seedha` | 🚧 In Progress | 5 books · 5 years · ~300 hrs |
| 🟠 **Gujarati** | `gujarati-seedha` | 📋 Planned | — |
| 🟣 **Marathi** | `marathi-seedha` | 📋 Planned | — |
| 🕉️ **Sanskrit** | `sanskrit-pravesh` | 📋 Planned | — |
| 🔢 **Vedic Maths** | `vedic-maths` | 📋 Planned | — |

---

## 📖 Hindi Seedha — 5-Year Programme

One book per year. Each year runs **40 weeks of study + 5 buffer weeks**, at **1 hr/week class + 30 min/week homework (~60 hrs/year)**. Designed to work equally well as a **formal Saturday/community school class** or **home study with a parent**.

| Year | Book | Title | Hindi Title | Age | Level | Hrs |
|---|---|---|---|---|---|---|
| **Year 1** | Book 1 | **Script, Sound & First Words** | लिपि, ध्वनि और पहले शब्द | 6–8 | Pre-A1 | ~60 hrs |
| **Year 2** | Book 2 | **Grammar & Vocabulary** | व्याकरण और शब्द भंडार | 8–10 | A1–A2 | ~60 hrs |
| **Year 3** | Book 3 | **Expression** | अभिव्यक्ति | 10–11 | A2–B1 | ~60 hrs |
| **Year 4** | Book 4 | **Intermediate & Literature** | मध्यवर्ती और साहित्य | 11–12 | B1–B2 | ~60 hrs |
| **Year 5** | Book 5 | **Fluency, Culture & Heritage** | प्रवाह, संस्कृति और विरासत | 12–13 | B2 | ~60 hrs |

**Total: 5 years · ~300 hrs · Pre-A1 → B2**

---

## 🗓️ How Each Year Works

```
45 weeks per year
├── 40 weeks of study  (1 chapter/week)
│   ├── Term 1: Weeks  1–10  + Term Review (Week 10)
│   ├── Term 2: Weeks 11–20  + Term Review (Week 20)
│   ├── Term 3: Weeks 21–30  + Term Review (Week 30)
│   └── Term 4: Weeks 31–40  + Term Review (Week 40)
└──  5 buffer weeks
    ├── Week 41–43: Year-end review & revision
    ├── Week 44:    Year-end assessment
    └── Week 45:    Celebration & preview of next year 🎉

Each week:
  Class time   1 hr    → New chapter: Encounter + Understand + Practice
  Homework     30 min  → Worksheet + Anki flashcard review
  ──────────────────────────────────────────────────────
  Total        1.5 hrs × 40 weeks = 60 hrs/year
```

---

## 🏗️ Repository Structure

```
openmool/
│
├── 📁 hindi-seedha/
│   ├── book-01-script-sound-firstwords/     # Year 1 | Pre-A1 | Age 6–8
│   │   ├── chapters/                        # 40 weekly chapter files
│   │   ├── exercises/                       # In-class printable worksheets
│   │   ├── homework/                        # Weekly take-home sheets
│   │   ├── audio-scripts/                   # Scripts for TTS audio
│   │   └── assessments/                     # Term & year-end tests
│   ├── book-02-grammar-vocabulary/          # Year 2 | A1–A2 | Age 8–10
│   ├── book-03-expression/                  # Year 3 | A2–B1 | Age 10–11
│   ├── book-04-intermediate-literature/     # Year 4 | B1–B2 | Age 11–12
│   └── book-05-fluency-culture-heritage/   # Year 5 | B2    | Age 12–13
│
├── 📁 anki-decks/                           # Anki flashcard decks (.apkg)
├── 📁 audio/                                # Generated audio (Indic-TTS)
│
├── 📁 scripts/
│   ├── generate_audio.py
│   ├── build_anki_deck.py
│   ├── frequency_vocab.py
│   └── transliterate.py
│
├── 📁 assets/
│   ├── images/
│   ├── fonts/
│   └── templates/
│
├── 📁 curriculum/
│   ├── SCOPE_AND_SEQUENCE.md
│   ├── CEFR_ALIGNMENT.md
│   ├── LESSON_PLAN_TEMPLATE.md
│   └── PARENTS_GUIDE.md
│
├── 📁 contributing-guides/
│   ├── HOW_TO_WRITE_A_CHAPTER.md
│   ├── HOW_TO_ADD_AUDIO.md
│   └── HOW_TO_BUILD_ANKI_DECK.md
│
├── CONTRIBUTING.md
├── OPEN_SOURCE_RESOURCES.md
├── CODE_OF_CONDUCT.md
└── LICENSE
```

---

## 📖 How Each Chapter Works

Every weekly chapter follows a **3-stage flow** designed to fit within a 1-hour class session, with homework reinforcing at home:

```
┌──────────────────────────────────────────────────────┐
│  CLASS TIME (1 hour)                                  │
│                                                       │
│  STAGE 1: ENCOUNTER  🌱  (15 min)                    │
│  A story, image, song or dialogue introduces content  │
│                                                       │
│  STAGE 2: UNDERSTAND  🔍  (20 min)                   │
│  Clear explanation, pattern tables, examples          │
│                                                       │
│  STAGE 3: PRACTICE  ✏️  (25 min)                     │
│  Guided in-class exercises & activities               │
└──────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────┐
│  HOMEWORK (30 min)                                    │
│                                                       │
│  STAGE 4: PRODUCE  🌟  (20 min)                      │
│  Creative take-home task — draw, write, speak         │
│                                                       │
│  STAGE 5: REVIEW  🃏  (10 min)                       │
│  Anki flashcard deck for the week's vocabulary        │
└──────────────────────────────────────────────────────┘
```

**Every chapter also includes:**
- 🎧 Audio for all Hindi words and sentences (AI4Bharat Indic-TTS)
- 🖨️ Printable in-class worksheet + separate homework sheet
- ✅ 5-question self-check with answer key
- 🏠 Family Activity — a 10-min activity with parents or grandparents
- 🃏 Weekly Anki deck (.apkg)

---

## 🎯 Learning Outcomes by Year

| After Year | CEFR | What the Child Can Do |
|---|---|---|
| Year 1 | Pre-A1 | Read & write Devanagari fluently; decode any word; use ~200 words |
| Year 2 | A1–A2 | Form correct sentences; use all tenses; hold simple conversations |
| Year 3 | A2–B1 | Speak & write expressively; tell stories; share opinions |
| Year 4 | B1–B2 | Read authentic literature; use idioms; navigate formal & informal Hindi |
| Year 5 | B2 | Communicate fluently; appreciate culture & poetry; complete a heritage project |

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

Full list → [OPEN_SOURCE_RESOURCES.md](OPEN_SOURCE_RESOURCES.md)

---

## 🚀 Getting Started

### For Learners, Parents & Teachers
Go to `hindi-seedha/book-01-script-sound-firstwords/chapters/` and open Week 1. PDFs in [Releases](https://github.com/JainElibrary/openmool/releases).

### For Contributors
```bash
git clone https://github.com/JainElibrary/openmool.git
cd openmool
pip install -r requirements.txt
python scripts/generate_audio.py --book 1 --chapter 1
python scripts/build_anki_deck.py --book 1
```
See [CONTRIBUTING.md](CONTRIBUTING.md).

---

## 📊 Progress Tracker

| Year | Book | Chapters | Homework Sets | Audio | Anki | Status |
|---|---|---|---|---|---|---|
| Year 1 | Script, Sound & First Words | 0 / 40 | 0 / 40 | ⬜ | ⬜ | 🚧 In Progress |
| Year 2 | Grammar & Vocabulary | 0 / 40 | 0 / 40 | ⬜ | ⬜ | 📋 Planned |
| Year 3 | Expression | 0 / 40 | 0 / 40 | ⬜ | ⬜ | 📋 Planned |
| Year 4 | Intermediate & Literature | 0 / 40 | 0 / 40 | ⬜ | ⬜ | 📋 Planned |
| Year 5 | Fluency, Culture & Heritage | 0 / 40 | 0 / 40 | ⬜ | ⬜ | 📋 Planned |

---

## 🤝 Contributing

We welcome teachers, parents, linguists, illustrators, developers, and anyone who loves Indian languages. See [CONTRIBUTING.md](CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

---

## 📜 License

**CC BY-SA 4.0** — Free to use, share, and adapt with attribution.

[![CC BY-SA 4.0](https://licensebuttons.net/l/by-sa/4.0/88x31.png)](https://creativecommons.org/licenses/by-sa/4.0/)

---

*Built with ❤️ for Indian children finding their roots, wherever in the world they are.*
*दुनिया में जहाँ भी हों, अपनी जड़ों से जुड़ो।*
