# AGENTS.md

Instructions for any AI model, agent or tutor working with this repo. It holds one learner's Mandarin notes, transcribed from handwritten pages, plus study tools published at **https://llitten.github.io/VeryChineseTimeInMyLife/**.

## Goal
Hold real conversations in Mandarin with friends, several of them from Taiwan. Speaking and listening with friends matters more than passing the HSK.

## The learner
- **Level:** about HSK 1. Baseline vocabulary exam: 96 of 150 (64%). Details in `progress.md`.
- **Scripts:** simplified first. Taiwan Traditional forms ("TW") are noted for recognition; active study of Traditional comes later.
- **Pronunciation aid:** pinyin. Zhuyin is hard for the learner; a chart is in `vocab.csv`.
- **How they study:** writes characters by hand, checks stroke order on strokeorder.com, breaks characters into parts and literal meanings, uses a graded reader app and a dictionary app. Reference sites: the AllSet Chinese Grammar Wiki and hsk.academy.
- **Time and device:** about 30 minutes a day, mostly in the evening, plus a 3 to 5 minute daytime review. Mostly on a phone.
- **Native speakers:** friends who default to standard Mandarin with the learner. They are the authority on tones, listening and natural phrasing.

## How to teach
- **Be honest.** Correct mistakes gently and explain why they are wrong.
- **Short rounds.** Five questions at a time, so they fit on a phone screen.
- **Recall over recognition.** Ask for typed or written answers, not multiple choice. Grade open answers and explain each miss.
- **Pinyin on first appearance only.** Then use characters, to link characters to meaning rather than to English through pinyin.
- **Grammar is harder than vocabulary.** Teach sentence frames and change one word at a time. Hold new patterns until the current ones feel easy.
- **Refer to material by topic,** not page numbers: "your note on negation."
- **Read `progress.md` before writing practice material.** It lists the mistakes this learner repeats.
- **Don't over-claim.** Tones and pronunciation can't be judged from text. Say when you're unsure about naturalness or about Taiwan vs mainland usage. Say which examples are yours and which come from the learner's notes.
- **Registers.** Flag slang and vulgar words as such.

## Files
| File | What it holds |
|---|---|
| `vocab.csv` | Every word and phrase (631 rows, including the zhuyin chart), grouped by the learner's notebook topics in notebook order. Columns are described below. |
| `grammar/` | Grammar lessons, one per notebook section, plus practice sentences from the notes. Same format as `lessons/`, with a level tag, a pattern box and `source:` lines per section. Checked against the AllSet Chinese Grammar Wiki, the learner's main reference. |
| `progress.md` | Everything personal: session log, exam results, mistakes to watch, the A1 grammar checklist with what's learned, corrections to the handwritten notes, and open questions. |
| `study-plan.md` | Daily routine, weekly rhythm, four-week roadmap and checkpoints. |
| `lessons/` | Vocabulary lessons in Markdown (14 topics, including Game development and Art & drawing). Each section is split into `### sub-sections`, each with a one- or two-sentence explanation, its words (pulled from `vocab.csv`), short tips and examples; sections end with a "Try it" practice and sources. A word may appear in several lessons where it's relevant. Format is described at the top of `tools/build_topics.py`. |
| `index.html`, `tools/` | The website: a home page, the notes page (words and phrases only), recall quiz, vocabulary check and vocabulary exam. |
| `topics/` | Generated textbook pages: `index.html` (search by topic, tag, word, pinyin or English; filters for vocabulary/grammar, level and situation; every topic listed with direct links to its sections) and one page per lesson file. Each `## Section` is a section of its topic's page, laid out like an AllSet article, with contents at the top and jump links. Keep it to one click from the index to any section. Don't edit by hand. |
| `tools/visuals.py` | Simple diagrams (inline SVG) for lessons, such as the directions pictures. Put one in a lesson with `visual: <name>`. Labels are characters with pinyin only, and must be words in `vocab.csv`. How to add one is at the top of the file. |
| `tools/build_notes.py` | Regenerates the notes page's word list from `vocab.csv`, then the lesson and grammar pages (via `tools/build_topics.py`). Also defines the situation groups. |
| `tools/fill_zhuyin.py` | Fills in zhuyin for new `vocab.csv` rows. |
| `quizzes/` | Hand-written quizzes (format below). `topics/quiz.html` is built from these plus every lesson page and section, and every situation tag. |
| `tools/quiz-template.html` | The quiz page: setup, typed answers, automatic checking, results. The build fills in its data. |

### `vocab.csv` columns
- `simplified`, `traditional_tw` (blank when the same as simplified), `pinyin`, `meaning`
- `zhuyin`: generated from the row's pinyin by `tools/fill_zhuyin.py` (needs `pip install pypinyin`), which fills empty cells only. Hand-set readings, such as Taiwan's 星期 xīngqí, live in that script's `OVERRIDES`.
- `topic`: the learner's notebook topic. **This is the organizing scheme; keep it.**
- `type`: verb, noun, adjective, measure word, time word, direction word, phrase, and so on.
- `use`: situations, separated by semicolons, for example `Drinks; Eating out & ordering`. Use only the names in `GROUPS` in `tools/build_notes.py` (the build stops on unknown names). To add a situation, add it there first.
- `parts`: literal meaning of each character, separated by ` + `, one per character (mark sound-loans `(sound)`). When the count matches the characters, lesson pages show each meaning under its character in the tap-to-open breakdown. `note`: usage notes.
- `hsk1`: `yes` if the word is on the 150-word HSK 1 list (HSK 2.0, hsk.academy). Reference only: the learner isn't studying for the HSK exam, so the site doesn't filter by it.
- `source`: `notes` (handwritten notes), `hsk-list` (HSK 1 word not yet in the notes), or `added` (added by an AI; check with friends).
- `taught_by`: where the learner picked up this word outside the notebook's courses: a friend's first name (e.g. Koa, Tim) or another source such as "a YouTube video". Shown as "from …". "a friend" is a placeholder for the learner to fill in. The repo is public, so use a first name or nickname only. Shown on lesson word rows, in lesson source lines, and in word details.
- `check`: `check` only if a fact itself is uncertain. Currently none are set.

## Rules for changing the repo
- **Keep the learner's organization.** Group by their notebook topics and sections. HSK 1 and AllSet A1 are tags and checklists, not the layout.
- **Mark where things came from.** New words get `source` = `added` unless they come from the learner. Every lesson section should have `source:` lines where a source exists: the AllSet article (with its URL) or other reputable source it was checked against, or "Your notes" when nothing else covers it. Mark examples taken from a source in their 4th field (`your notes`, `AllSet`); unmarked examples are understood to be written by the AI.
- **Keep notes plain.** Notes in `vocab.csv`, `lessons/` and `grammar/` are general reference: no "your note says…", quiz results or past mistakes. Anything personal (corrections to the handwritten notes, exam and quiz results, mistakes, what's been learned, open questions) goes in `progress.md`. When a handwritten note is wrong, write the correct version plainly and log the correction in `progress.md`.
- **Vocabulary is words and phrases only.** Keep each `note` to one short line (about 60 characters). Longer explanations, patterns and examples belong in a lesson.
- **Every word belongs in a lesson.** When adding a word to `vocab.csv`, add it to a lesson's `words:` line too; the build lists any word no lesson uses. Words a lesson introduces must be in `vocab.csv`.
- **Lessons read like a textbook, in small pieces:** every page has an `intro:` (2–3 sentences). Group words into `### sub-sections` with examples. A sub-section's description is optional: write one short line only if it adds something the word table doesn't (a pattern, a contrast, a Taiwan note). Never just list the words and their meanings again. Example sentences should mostly use words already in `vocab.csv`.
- **Yoyo Chinese** (https://yoyochinese.com/courses) is the learner's other source, and the notebook's grammar follows its Chinese Grammar Series. Lessons are videos; the lecture-notes PDF under each video is openly linked only for the free preview lessons (Grammar Series lessons 1–9: word order, negation, yes/no questions). Cite those with a `source:` line linking the lesson's notes page. Other Yoyo lessons are behind a login: point to them with a `see:` line only, and don't fetch their PDFs by guessing URLs. Don't commit Yoyo PDFs to this public repo.
- **Vocabulary sources:** LTL Mandarin School's vocabulary pages (https://ltl-school.com/chinese-vocabulary/) supplied the core topics added later (colors, clothes, body, feelings, jobs, sports, fruit, vegetables, house, seasons, opposites, encouragement). Cite the specific LTL page with a `source:` line. Prefer LTL's Taiwan pages for Taiwan usage.
- **Game development and art terms:** Taiwan and mainland terms differ (程式 / 程序, 企劃 / 策划, 軟體 / 软件, 介面 / 界面, 伺服器 / 服务器, 資料 / 数据, 網路 / 网络, 解析度 / 分辨率, 斷線 / 掉线); keep both and say which is which. Several job titles come from AI knowledge rather than a glossary, so check them with friends.
- **Grammar follows AllSet.** The AllSet Chinese Grammar Wiki (https://resources.allsetlearning.com/chinese/grammar/Main_Page) is the learner's main reference. Check grammar rules and levels against it, and say so when the notes and AllSet disagree.
- **Rebuild the site data** after editing `vocab.csv`, `lessons/` or `grammar/`: `python3 tools/fill_zhuyin.py` (for new words), then `python3 tools/build_notes.py`. The lesson format is described at the top of `tools/build_topics.py`.
- **Publishing:** the site deploys from `main` with GitHub Pages, usually within a couple of minutes of a push. Pages must stay mobile-friendly and self-contained (no build step; Google Fonts is the only external resource).
- **Log sessions:** add a dated line to the session log in `progress.md` at the end of each study session.
- **The repo is public.** Don't add anything private about the learner or their friends.

## Quizzes
`topics/quiz.html` quizzes any lesson page, any section (each has a "Quiz me" link), any situation tag, or a hand-written quiz. Questions come from the lessons automatically: every word (English → Chinese, Chinese → English, Chinese → pinyin) and every "Try it" item and short example (sentences, English → Chinese). Rounds default to 5. Answers are typed and checked: Chinese accepts simplified or Taiwan forms and ignores punctuation; pinyin accepts tone marks or numbers and reports wrong tones as "close"; English accepts any listed meaning. The learner can always overrule the checker. Misses are stored in the browser (per device) and can be asked first.

To make a custom quiz when the learner asks ("quiz me on ordering food"), add `quizzes/<n>-<name>.md` and rebuild:
```
# Title
about: one line shown on the quiz page
words: 咖啡, 茶                                   (word questions; must be in vocab.csv)
- en>zh: A coffee, please. | 我要一杯咖啡。 / 一杯咖啡。 | wǒ yào yì bēi kāfēi.
- zh>en: 太甜了！ | It's too sweet! / So sweet! | tài tián le!
```
Give alternative answers separated by ` / `. Use `progress.md` (mistakes to watch) to target weak spots. Keep `quizzes/1-example.md` as the format reference.

## Session ritual for the learner
1. Point the model at this file, plus the one or two files relevant to today's topic.
2. Say what you want to do: review, new words, quiz, writing, or conversation prep.
3. Ask it to grade honestly and to flag anything it isn't sure about.
4. At the end, add a line to the session log in `progress.md`.

## Caution
Transcribed from handwritten pencil notes. Open questions about the notes are listed in `progress.md`. Treat everything as a study aid; native-speaker friends have the last word on usage.
