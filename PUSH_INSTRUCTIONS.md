# 🚀 How to Push OpenMool Files to GitHub
## Step-by-step for https://github.com/JainElibrary/openmool

---

## One-Time Setup (do this first)

```bash
# 1. Clone your new repo to your computer
git clone https://github.com/JainElibrary/openmool.git
cd openmool

# 2. Check what's already there (README and .gitignore from GitHub)
ls -la
```

---

## Copy the Files In

Download all the files from this session and copy them into your cloned `openmool/` folder, replacing the existing README.md.

The folder structure to recreate locally:

```
openmool/
├── README.md                          ← replace the GitHub-generated one
├── LICENSE
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── OPEN_SOURCE_RESOURCES.md
├── requirements.txt
├── hindi-seedha/
│   ├── book-01-script-and-sound/
│   │   └── README.md
│   ├── book-02-first-words/
│   ├── book-03-grammar-foundations/
│   ├── book-04-reading-and-listening/
│   ├── book-05-speaking-and-writing/
│   ├── book-06-intermediate-hindi/
│   └── book-07-fluency-and-culture/
├── anki-decks/
├── audio/
├── scripts/
│   ├── generate_audio.py
│   └── build_anki_deck.py
├── assets/
│   ├── images/
│   ├── fonts/
│   └── templates/
├── curriculum/
│   ├── SCOPE_AND_SEQUENCE.md
│   └── PARENTS_GUIDE.md
└── contributing-guides/
    └── HOW_TO_WRITE_A_CHAPTER.md
```

---

## Push to GitHub

```bash
# Stage all files
git add .

# Commit with a meaningful message
git commit -m "feat: initial OpenMool curriculum structure

- Add 7-book Hindi Seedha curriculum scaffold
- Add full 45-week scope and sequence
- Add CC BY-SA 4.0 license
- Add contributing guides and chapter template
- Add Python scripts for audio and Anki deck generation
- Add Parents Guide and open source resources catalog"

# Push to GitHub
git push origin main
```

---

## Verify

Visit https://github.com/JainElibrary/openmool — you should see the full README rendered beautifully with the OpenMool branding. 🌱

---

## Next Steps After Pushing

1. Go to **Settings → General** and add topics: `hindi`, `language-learning`, `india`, `diaspora`, `open-source`, `kids`, `education`, `devanagari`
2. Enable **Discussions** under Settings → General → Features
3. Pin the repo to your GitHub profile
4. Start writing Book 1, Chapter 1! 🎉


bash# In your cloned openmool folder:

# 1. Create the folder structure
mkdir -p hindi-seedha/book-01-script-sound-firstwords/chapters
mkdir -p hindi-seedha/book-01-script-sound-firstwords/homework
mkdir -p hindi-seedha/book-01-script-sound-firstwords/exercises
mkdir -p hindi-seedha/book-01-script-sound-firstwords/audio-scripts
mkdir -p hindi-seedha/book-01-script-sound-firstwords/assessments
