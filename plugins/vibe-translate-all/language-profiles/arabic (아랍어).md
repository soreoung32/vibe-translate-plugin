---
language: Arabic
language_ko: 아랍어
language_code: ar
profile_file: arabic (아랍어).md
rank_tier: 1
created: 2026-11-07
sources:
  - https://www.languagesunlimited.com/?p=17279 (Netflix general limits used as a fallback)
  - https://backlothelp.netflix.com/hc/en-us/articles/215517947 (Netflix Arabic guide; page could not be fetched in this session)
overall_confidence: low
native_review_recommended: true
native_reviewed: false
---

# Arabic (아랍어): English -> Arabic translation profile

## 1. Target variety and audience
- Modern Standard Arabic (MSA, الفصحى) in simplified, widely understood vocabulary ("white Arabic"), Arabic script, right-to-left. Audience: pan-Arab (Egypt, Saudi Arabia, Algeria, Iraq, Morocco and diaspora) whose spoken dialects differ strongly; MSA is the only written variety all of them read.
- Dialect words appear only to mark a joke or a quoted voice, and only if the specialist can justify them; default is MSA.

## 2. Register and address
- Arabic has no T/V pronoun pair; politeness comes from titles, vocatives, word choice and verb form. Default for creator-to-viewer talk: warm, simple MSA without archaic vocabulary.
- Mapping cues from the context pack: elders, strangers, officials -> titles (أستاذ/أستاذة، دكتور/دكتورة، سيدي، حضرتك) and fuller phrasing; close friends -> first names, يا + name, shorter words; family -> kinship terms (أمي، أبي، أخي).
- Greetings and religious formulae (السلام عليكم، إن شاء الله، الحمد لله) are culturally loaded: render by function and the speaker's cultural background in the pack, not automatically.

## 3. Pronouns, gender and number
- "You" has five forms: أنتَ (m sg), أنتِ (f sg), أنتما (dual), أنتم (m pl), أنتنّ (f pl). English "you" shows none: resolve from the intent and the pack; for a mixed or unknown audience (viewers) use the masculine plural/generic.
- Verbs, adjectives, participles, relative pronouns and numerals agree in gender and number; there is a dual. First-person adjectives reveal the speaker's gender ("أنا متعبٌ / متعبةٌ"). If the speaker's gender is unknown, use a verb-based phrasing that avoids a gendered adjective and put it on the specialist's list.
- Subject pronouns are dropped when the verb already marks the person.

## 4. English -> Arabic contrasts (core)
1. **Five forms of "you"**. Cause: English has one. Example: "You did it" -> فعلتَ (to a man) / فعلتِ (to a woman) / فعلتم (to a group). Prevention: resolve the addressee's gender and number from the pack before writing.
2. **Speaker gender in first-person predicates**. Example: "I'm tired" -> أنا متعب / أنا متعبة. Prevention: check the speaker; avoid by rewording only when unknown.
3. **No present-tense "to be" and no verb "to have"**. Example: "She is a doctor" -> هي طبيبة (nominal sentence, no verb); "I have a dog" -> عندي كلب / لديّ كلب. Prevention: do not insert كان unless past; express possession with عند / لدى / مع.
4. **Word order: VSO vs SVO, and the construct state (idafa)**. Example: "the teacher's book" -> كتاب المعلم (first noun has no ال); "the big house" -> البيت الكبير (adjective follows and repeats the article). Prevention: reverse English possessive and adjective order; check definiteness agreement.
5. **Dual and broken plurals, odd number agreement**. "two books" -> كتابان (dual, no numeral); "three girls" -> ثلاث بنات but "three boys" -> ثلاثة أولاد (3-10 take the opposite gender form). Prevention: check numeral-noun gender and the dual.
6. **Aspect system and negation by tense**. Past -> perfect verb; present/future -> imperfect (future with سـ / سوف). Negation: لم + jussive (past), لن (future), لا (present), ليس (nominal sentences). Example: "I didn't go" -> لم أذهب; "I won't go" -> لن أذهب. Prevention: choose the negator by tense and sentence type.
7. **Phrasal verbs and prepositions**. Arabic verbs govern fixed prepositions; "look for" -> بحث عن, "depend on" -> اعتمد على. Prevention: translate the meaning, then attach the verb's own preposition.
8. **Diglossia: spoken English vs written MSA**. Casual English ("gonna", "dude", "like") has no MSA equivalent; literal MSA sounds like a news bulletin. Prevention: keep MSA grammar with simple, short, spoken-sounding words; allow a single colloquial interjection if the speaker's tone needs it and the specialist approves.
9. **Names and loanwords**. Latin names are transliterated into script that omits short vowels: "Chris" -> كريس; p -> ب and v -> ف (Paris باريس، Pepsi بيبسي). Variable terms: computer حاسوب vs كمبيوتر; internet الإنترنت. Prevention: use the glossary, otherwise the most common form; keep one spelling per name across the video.
10. **Religion-linked expressions**. "Oh my god" -> يا إلهي / يا الله; "thank God" -> الحمد لله; "bless you" has no direct counterpart (يرحمكم الله only in specific contexts). Prevention: render by function and avoid blasphemy-sounding literal profanity.
11. **Profanity**. MSA has no exact equivalent of English f-words; choices are an MSA mild expression, a colloquial strong word, or a toned-down rendering. Prevention: match emotion strength, flag the decision, and let the specialist set native_review.
12. **Mixed-direction text**. Latin words, numbers and punctuation inside an RTL line can be reordered by the player and the final punctuation can jump to the wrong side. Prevention: insert a right-to-left mark (U+200F) at the end of lines ending in punctuation, and left-to-right marks around Latin words or numbers (section 7).
13. **Expansion**. Arabic is usually shorter in characters than English but connected letters and added particles (ال، و، ب، ل) can lengthen lines; check against the character count, not word count.

## 5. Idiom, humor, slang, profanity
- Translate idioms by sense with Arabic proverbs only when the register fits ("break a leg" -> بالتوفيق). Puns rarely carry; keep the point with a different play if possible, otherwise flag.
- Keep brand names, platform names and widely used English terms in Arabic script (يوتيوب، بودكاست) or Latin script if the creator uses them on screen.

## 6. Sensitive terminology
- Identity terms: the derogatory شاذ ("deviant") is common but offensive; community-preferred are مثلي / مثلية (mithli / mithliyya) and متحول جنسيًا for transgender. Homosexuality is illegal or socially sensitive in many Arab countries: flag, do not soften silently, and never decide publication questions.
- Religion: "God" in Arabic is الله for Muslims and Christians alike; treat religious expressions with care. Politics: Persian/Arabian Gulf naming, Palestine/Israel, Western Sahara, Syria and Iraq terminology are contested: use neutral wording and flag.
- Disability: ذوو الإعاقة / ذوو الاحتياجات الخاصة (avoid معاق).

## 7. Typography and numbers
- Punctuation: Arabic comma ،, question mark ؟, semicolon ؛; ellipsis three periods; quotation marks « » or " ". Speaker dash "-" at the start of each line (it appears on the right in RTL).
- Digits: Western digits 0-9 by default for broad readability (confidence: low); Eastern Arabic-Indic digits ٠١٢٣ are also correct but vary by country. Never mix both in one file.
- Omit tashkeel (diacritics) except where ambiguity would change the meaning. Avoid tatweel for stretching.
- Add U+200F at line ends with punctuation; wrap Latin words and numbers with U+200E or U+200F so punctuation does not migrate. Percent sign ٪ or %; use one.
- Line breaks: do not separate a noun from its adjective or construct partner, a preposition from its object, or a number from its counted noun.

## 8. Subtitle limits
```yaml
subtitle_limits:
  max_lines: 2
  max_chars_per_line: 42
  max_cps: 17
  counting: characters
  count_spaces: true
  count_punctuation: true
  min_duration_sec: 0.833
  max_duration_sec: 7
  direction: rtl
  no_space_script: false
  line_break_rules:
    - break at phrase boundaries
    - do not separate noun from adjective, idafa pair, preposition from object, or number from its noun
    - bidi marks (U+200E / U+200F) are invisible and not counted
  source: estimated from Netflix general defaults (https://www.languagesunlimited.com/?p=17279); Arabic-specific values not verified
  confidence: low
```

## 9. YouTube
- YouTube Studio language: Arabic (ar). Whether regional Arabic variants are offered, and the Korean UI label (아랍어), are not verified. File encoding UTF-8 without a byte-order mark preferred.

## 10. Quality red flags
- Wrong gender/number on "you" or speaker adjectives; English SVO word order; missing nominal sentence (inserting a copula); wrong negator for the tense; dialect mixing; Latin or numbers causing punctuation to appear at the wrong end; inconsistent name spelling; Western and Eastern digits mixed; literal profanity or blasphemy; word-by-word idioms.
- Back-checker and specialist must double-check: addressee gender/number, negation, bidi display, religion-related phrases, and any identity-related term.

## 11. Default decisions for the language-specialist
- Variety: MSA, simple register; no dialect unless the intent file demands it.
- Addressing viewers: masculine plural; one named person: that person's gender from the pack.
- Speaker gender unknown: avoid gendered adjectives by rewording; otherwise follow the pack, then the masculine.
- Profanity: use the mildest Arabic expression that preserves the emotion; mark native_review: yes whenever a swear word is rendered.
- Religious formulae: keep when the speaker's culture marks them; otherwise render by function.
- Digits: Western; punctuation: Arabic marks; add bidi marks per section 7.

## 12. Confidence and limits
- Arabic-specific subtitle limits were not verified; the values are Netflix general defaults and may be wrong for Arabic (confidence: low).
- Digit style, quote style, YouTube label and bidi handling by specific players (confidence: low).
- Whole profile benefits from native review before large-scale use, especially identity terms, religious expressions and profanity.
