---
language: Thai
language_ko: 태국어
language_code: th
profile_file: thai (태국어).md
rank_tier: (see multi-language-reference/language-config.md)
created: 2026-11-08
sources:
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/220448308-Thai-Timed-Text-Style-Guide (Netflix Thai guide: 35 chars/line excluding tone marks and above/below vowels, 2 lines, 17 CPS adult, no periods or question marks, numerals, mai yamok spacing, quotes, ellipsis, dual-speaker hyphen, pronouns ฉัน/เค้า, Korean name order, ORST dictionary)
  - https://backlothelp.netflix.com/hc/en-us/articles/215758617 (Netflix general requirements: min 5/6 s, max 7 s per event)
  - https://www.w3.org/International/sealreq/thai/ (W3C Thai layout: spaces separate phrases, not words; native digits exist)
  - https://en.wikipedia.org/wiki/Thai_language (pronouns chosen by gender and relative status; obligatory classifiers with numerals; uninflected verbs/nouns; optional aspect markers; reduplication and พวก for plural)
  - https://dictionary.orst.go.th (Royal Society dictionary; the reference Netflix requires for spelling)
overall_confidence: medium
native_review_recommended: true
native_reviewed: false
---

# Thai (태국어): English -> Thai translation profile

## 1. Target variety and audience
- Standard Central Thai in Thai script, as used in Bangkok media (language-config.md: standard Thai). No Isan, Northern or Southern dialect forms unless the context pack characterises a speaker that way.
- Audience: viewers in Thailand, heavy mobile viewing, strong K-content fandom; Korean names, food and pop-culture words are often already familiar in Thai transliteration.

## 2. Register and address
- Thai marks politeness with three tools English lacks: pronoun choice, kinship/seniority terms used as pronouns, and sentence-final particles. All three must be fixed per relationship.
- Creator -> viewers default: friendly-polite. Viewers = "ทุกคน" (everyone); self = "เรา" (neutral, warm) or ผม (male) / ฉัน, เค้า (female, casual); polite particles ครับ (male speaker) / ค่ะ, คะ (female speaker) on greetings, thanks and requests, not on every sentence. Casual softeners: นะ, น้า, จ้า, เนอะ.
- Mapping context-pack cues:
  - Older addressee (senior, older sibling-like, older colleague) -> "พี่" as "you"; speaker calls self "น้อง" or by nickname, or ผม/หนู; add ครับ/ค่ะ.
  - Younger addressee -> "น้อง" or nickname; self "พี่".
  - Parent-age -> ลุง/ป้า (older than one's parent), น้า/อา (younger); self "หนู" (child/young woman) or ผม.
  - Close same-age friends -> เรา/แก, ฉัน/แก, เค้า/ตัวเอง (cute/romantic); กู/มึง only if the pack shows rough, intimate banter or anger: it is rude to outsiders.
  - Strangers, service, formal -> คุณ; ผม/ดิฉัน; full particles. ดิฉัน is formal/business only.
- Fix one pronoun pair per relationship and keep it; switch only when the original switches (e.g. intimate -> กู/มึง in a fight). Log every switch.

## 3. Pronouns, gender and number
- Gender is not marked on nouns, verbs or adjectives. It surfaces in the speaker's own self-pronoun (ผม = male) and polite particle (ครับ vs ค่ะ/คะ). So every speaker's gender identity must be known before writing a single polite sentence.
- LGBTQ speakers: many gay men and trans women use ค่ะ and feminine self-reference; trans men use ครับ. Follow the context pack (stated identity, how the speaker self-presents). If unknown, use the speaker's apparent gender presentation from the pack, and put it on the specialist's list.
- Subject and object are dropped freely once clear; leaving "I/you" in every line is translationese.
- Third person: เขา (he/she/they, neutral), เธอ (she, written/narrative; also "you" to a peer), มัน (it; for a person = contempt or very close friend). Singular "they" -> เขา or the person's name/role; no change needed.
- Plural: nouns do not inflect. Use พวก (พวกเรา, พวกเขา), reduplication (เด็ก ๆ), or classifiers with numbers.

## 4. English -> Thai contrasts (core)
1. **Gendered polite particles.** Cause: English politeness is neutral; Thai ending ครับ/ค่ะ exposes the speaker's gender. Example: "Thank you!" -> "ขอบคุณครับ" (male speaker) / "ขอบคุณค่ะ" (female). Prevention: take gender from the intent file / context pack speaker list; never mix particles within one speaker.
2. **ค่ะ vs คะ spelling.** ค่ะ = statements, คะ = questions and vocative "นะคะ". Example: "Really?" -> "จริงเหรอคะ", not "จริงเหรอค่ะ". Prevention: back-checker checks every question ending. A very common native and AI error.
3. **No question mark, so the particle must carry the question.** Netflix Thai bans "?" and periods. Example: "You ate?" -> "กินข้าวยัง" / "กินแล้วเหรอ"; "Is it good?" -> "อร่อยไหม" (colloquial มั้ย). Prevention: every English question needs ไหม/มั้ย, เหรอ/หรอ, ใช่ไหม, ยัง, ป่ะ, หรือเปล่า; English rising-intonation questions ("You're serious?") -> "จริงดิ" / "เอาจริงเหรอ".
4. **Pronoun and seniority choice.** Cause: English "you" hides age and closeness. Example: "Can you help me?" -> "พี่ช่วยหน่อยได้ไหมคะ" (to an older person) vs "แกช่วยเราหน่อยดิ" (to a close friend). Prevention: section 2 mapping; ages and relationships from the context pack / decision log.
5. **Tense and aspect over-marking.** Thai verbs do not inflect; markers are optional in speech. Example: "I went to Seoul last year" -> "ปีที่แล้วไปโซลมา", not "ปีที่แล้วฉันได้ไปโซลมา" ("ได้" before a verb as past-tense marker is a known English-induced calque). Also avoid กำลัง for every "-ing" and จะ for every "will". Prevention: let time words and แล้ว / มา / อยู่ carry time.
6. **Passive voice is adverse.** ถูก/โดน = something bad happened to the subject. Example: "I got dumped" -> "โดนทิ้ง"; "I got invited" -> "ได้รับเชิญ" or "เขาชวนไป", never "ถูกเชิญ". "ถูก...โดย..." agent phrases read like a translated news article. Prevention: decide adverse vs good from the intent file; otherwise make it active.
7. **Classifiers.** Numbers require a classifier after the noun. Example: "two cats" -> "แมวสองตัว"; "three friends" -> "เพื่อนสามคน"; "a cup of coffee" -> "กาแฟแก้วหนึ่ง". Prevention: never "สองแมว"; check classifier with the ORST dictionary when unsure.
8. **Kinship terms are more specific.** "aunt/uncle" -> ป้า/ลุง (older than parent), น้า (mother's younger sibling), อา (father's younger sibling); "brother" -> พี่ชาย / น้องชาย; "cousin" -> ลูกพี่ลูกน้อง. Prevention: side and age from the pack; if unknown, use ญาติ (relative) or flag.
9. **Discourse fillers and particles carry tone.** English intonation and "like / you know / I mean" map to แบบ, อะ, อ่ะ, ก็, คือ, นะ, ดิ, เลย. Example: "It was, like, so good" -> "แบบ อร่อยมากอะ". "Seriously, stop" -> "พอเลยนะ". Prevention: add one particle matching the pack's emotion; never stack three (Netflix SDH section also says limit อะ).
10. **Calques and false friends.** "Oh my God" -> "โอ้พระเจ้า" (dubbing-style translationese) - use "ตายแล้ว", "โห", "ว้าย", "พระเจ้าช่วย" by tone. "make sense" -> "ก็จริง", "เข้าใจได้" (not "สมเหตุสมผล" in chat). "literally" (intensifier) -> "แบบ...จริง ๆ", not "ตามตัวอักษร". "I'm good" (declining) -> "ไม่เป็นไร". "Good job" -> "เก่งมาก". "Have a nice day" -> "ขอให้เป็นวันที่ดีนะ" (acceptable, common on YouTube).
11. **Loanwords: Thai script vs Latin.** YouTube/internet words are normally written in Thai script: โอเค, ไลก์ / ไลค์, ซับสไครบ์ (or กดติดตาม), คอมเมนต์, คลิป, แชร์, ไลฟ์. Royal Society spelling omits tone marks in many loans (ไลก์) while popular spelling adds them (ไลค์) (confidence: low). Prevention: pick one form per term per file; register it in the terminology table.
12. **Proper nouns and transliteration.** Personal names in Thai script; Korean names family name first with no space (Netflix), e.g. "Kim Min-ji" -> "คิมมินจี" (confidence: low; many Thai fan media write "คิม มินจี"). Countries/cities: เกาหลีใต้, ญี่ปุ่น, อเมริกา (casual) / สหรัฐฯ, โซล, ปูซาน. Netflix stays "Netflix"; Latin-script brand names may stay Latin if that is how Thai viewers see them (e.g. YouTube, iPhone). Do not invent Thai translations for proper names; check the glossary first.
13. **Royal and monastic vocabulary (ราชาศัพท์).** English uses ordinary verbs for royals and monks; Thai requires special vocabulary. Example: "The King ate" -> "ทรงเสวย", not "กิน"; "the monk ate" -> "ฉัน" (verb). Prevention: any mention of Thai royalty or monks goes to the specialist; flag (see section 6).
14. **Culture-specific references.** Thai calendar is Buddhist Era (B.E. = C.E. + 543), but Netflix forbids converting C.E. years; keep the English year. Convert imperial units to metric unless plot-relevant. Do not convert currency (ดอลลาร์, วอน). US school grades, holidays: keep and gloss lightly (Thanksgiving -> "วันขอบคุณพระเจ้า").

## 5. Idiom, humor, slang, profanity
- Idioms: render the effect; use a Thai idiom when it fits ("piece of cake" -> "ง่ายจะตาย" / "หมู ๆ"); avoid proverb-heavy สำนวน that sounds like a school essay.
- Puns: rebuild only if the specialist proposes a Thai pun; otherwise keep the point and flag.
- Laughter written as 555 (5 = "ha") is chat style; not used in subtitles.
- Profanity (Netflix: match severity, never soften or harden). Rough scale (confidence: low): mild "เวร", "ให้ตาย", "เชี่ย" (euphemistic); medium "แม่ง", "ชิบหาย"; strong "เหี้ย", "ไอ้สัส", "มึง/กู" used aggressively. "Fuck!" exclamation -> "เหี้ย" / "แม่ง"; "Damn it" -> "แม่งเอ๊ย" / "เวรเอ๊ย".
- Keep as-is or in established Thai transliteration: OK (โอเค), vlog (วล็อก), YouTube, idol (ไอดอล), fan (แฟนคลับ), K-pop, brand names.

## 6. Sensitive terminology (flag, never decide publication)
- Monarchy: any reference to the Thai royal family is legally sensitive (lèse-majesté, Criminal Code s.112). Flag every instance, require ราชาศัพท์, never joke-translate.
- Buddhism: Buddha images as decoration, tattoos or jokes are sensitive; monks take special vocabulary.
- LGBTQ+: neutral "LGBTQ+", "ความหลากหลายทางเพศ", "เกย์", "เลสเบี้ยน", "คนข้ามเพศ" (trans), "ไบเซ็กชวล". "กะเทย" is a self-identifier for some but derogatory from outsiders; "ตุ๊ด", "แต๋ว" are slurs. "ทอม/ดี้" are local identities, not synonyms of "lesbian". "come out" -> "เปิดตัว", "come out" as LGBTQ -> "เปิดตัวว่าเป็น...". Same-sex marriage law in force since 2025 ("สมรสเท่าเทียม") (confidence: low on date wording).
- Disability: "คนพิการ" (legal term), "ผู้พิการทางการได้ยิน" (hearing); avoid "ไอ้ใบ้", "ไอ้บ้า". Mental health: "โรคซึมเศร้า" (depression), "โรควิตกกังวล" (anxiety disorder); avoid "บ้า" as diagnosis.
- Skin colour: lighter skin is a beauty norm; "ดำ" as an insult and "ไอ้มืด" are slurs; use "คนผิวดำ".
- Politics: Thai-Cambodian border disputes, southern provinces, coups: flag.

## 7. Typography and numbers
- No spaces between words; a single space separates phrases and sentences (W3C). Do not insert spaces between Thai words, and do not drop the space between sentences.
- No periods, no question marks; exclamation marks sparingly, no space before (Netflix).
- Numbers (Netflix): 1-10 spelled out in Thai (หนึ่ง ... สิบ), above 10 in Arabic digits; sentence-initial numbers spelled out unless space/CPS require digits; round numbers in short Thai form (แปดแสน); scores, dates, times numeric ("6 ตุลาคม", "9:15 น."). Use Arabic digits, never Thai digits (๑๒๓) in subtitles. Colloquial clock words (สองทุ่ม = 8 p.m.) are fine in speech.
- Separators: decimal point, thousands comma (1,500 บาท).
- Mai yamok ๆ: no space before, one space after: "จริงๆ แล้ว" (Netflix; Royal Society style "จริง ๆ" differs, pick Netflix in subtitles). Max two ๆ.
- Paiyannoi ฯ in fixed abbreviations: กรุงเทพฯ, สหรัฐฯ.
- Quotes “ ” with no inner spaces, nested ‘ ’. Ellipsis U+2026, never at subtitle start. Two speakers: "- " at the start of each line, one speaker per line.
- No capitalization in Thai. Acronyms without periods (FBI), or established Thai name (องค์การอนามัยโลก).
- Spelling reference: ORST dictionary (dictionary.orst.go.th); Netflix forbids Longdo.

## 8. Subtitle limits
```yaml
subtitle_limits:
  max_lines: 2
  max_chars_per_line: 35
  max_cps: 17
  counting: graphemes
  count_spaces: true
  count_punctuation: true
  min_duration_sec: 0.833
  max_duration_sec: 7
  direction: ltr
  no_space_script: true
  line_break_rules:
    - one line preferred; break only above 35 counted characters
    - count base characters only; tone marks and above/below vowels are not counted (Netflix), approximated by grapheme clusters
    - break only at an existing inter-phrase space or a word boundary; never inside a word, no hyphenation
    - never separate a leading vowel (เ แ โ ใ ไ) from its consonant, a numeral from its classifier, or a sentence from its final particle (ครับ ค่ะ นะ)
    - never start a line with ๆ or ฯ
    - bottom-heavy pyramid; never leave one or two words alone on the top line
  source: https://partnerhelp.netflixstudios.com/hc/en-us/articles/220448308-Thai-Timed-Text-Style-Guide
  confidence: high
```
- 35/2/17 and the counting rule are stated by Netflix (high). Whether spaces count toward CPS is not stated: count_spaces: true is an estimate (confidence: low). Durations (0.833 s / 7 s) from Netflix general requirements (confidence: medium); reference only.
- no_space_script: true because Thai has no word spaces; the check script must not treat Thai phrase spaces as word boundaries for word-splitting checks.

## 9. YouTube
- YouTube Studio language: Thai (th), Korean UI "태국어" expected. Not verified against a YouTube help page in this session (search did not return the official list); "th" is the ISO 639-1 code and the code in language-config.md. No regional variants. UTF-8; text in NFC (Thai has no precomposed alternatives, but ำ must be the single character U+0E33, not ํ + า).

## 10. Quality red flags
- Wrong or mixed particles (ครับ from a female speaker, คะ/ค่ะ swapped), ครับ/ค่ะ on every line (stiff).
- Pronoun inflation: ฉัน/คุณ in every line; คุณ between close friends (cold); ดิฉัน in casual talk.
- "?" or "." left in the file; English punctuation habits; spaces between every word; Thai digits.
- Calques: "ได้ + verb" for past, "ถูก" for neutral passive, "โอ้พระเจ้า", "มันคือ..." for "it is" ("มันคือวันที่ดี"), "ในขณะที่", "ซึ่ง" chains.
- Missing classifiers; English word order "สองแมว".
- Latin and Thai mixed inconsistently for the same loanword.
- Back-checker and specialist must check: speaker gender vs particles, pronoun pair consistency, question particles, profanity strength, any royal/monk/religious reference.

## 11. Default decisions for the language-specialist
- Creator -> viewers: เรา (self) + ทุกคน; ครับ/ค่ะ on greetings, thanks, sign-offs; นะ/เนอะ elsewhere.
- Unknown speaker gender: restructure to avoid particle and self-pronoun (use เรา, drop ครับ/ค่ะ, use นะ); flag.
- Unknown relative age: คุณ for strangers; เรา/แก for peers if the pack shows closeness; flag.
- Passive: active voice unless adverse (โดน) fits the intent.
- Numbers, mai yamok, loanword spelling: section 7 and terminology table defaults.
- Fillers ("like", "you know"): drop when CPS requires; otherwise แบบ / อะ.

## 12. Confidence and limits
- Limits 35/2/17 and counting from the Netflix Thai guide (high); count_spaces estimated (low); durations medium.
- Low confidence, native review needed: profanity scale; Korean name spacing (คิมมินจี vs คิม มินจี); Royal Society vs popular loanword spelling (ไลก์/ไลค์); LGBTQ term connotations and the marriage-law wording; creator self-pronoun default (เรา vs gendered).
- YouTube Studio name/code and Korean UI label not verified from YouTube.
- Pronoun and particle mapping drawn from Netflix guidance, Wikipedia and general knowledge, not an academic grammar.
