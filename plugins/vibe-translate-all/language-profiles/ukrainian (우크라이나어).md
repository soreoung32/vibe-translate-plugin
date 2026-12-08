---
language: Ukrainian
language_ko: 우크라이나어
language_code: uk
profile_file: ukrainian (우크라이나어).md
rank_tier: see multi-language-reference/language-config.md
created: 2026-11-08
sources:
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/115002229068-Ukrainian-Timed-Text-Style-Guide (Netflix Ukrainian guide: 42 chars, 2 lines, 17/13 CPS, « », "…", dual-speaker hyphen without space, numbers, "68 %", straight apostrophe, profanity, names)
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617 (Netflix general requirements: min 5/6 s, max 7 s per event)
  - https://en.wikipedia.org/wiki/Ukrainian_orthography_of_2019 (2019 Pravopys, in force; feminitives normative; transition ended 2024)
  - https://globalvoices.org/2022/09/20/gender-equality-in-ukrainian-language-feminine-forms-of-professions-now-given-full-recognition/ (feminitives in official use)
  - https://www.wikiwand.com/en/articles/Russianism (definition and examples of Russianisms in Ukrainian)
  - https://languagehat.com/surzhyk/ (surzhyk background)
  - https://oriental.bulletin.knu.ua/en/article/view/4049 (no unified standard for Korean names in Ukrainian screen translation)
  - https://en.wikipedia.org/wiki/Cyrillization_of_Korean (Kontsevich system, Russian-oriented)
  - https://dpss.gov.ua/news/slovnyk-bezbariernosti-liudyna-z-invalidnistiu (state guidance: "людина з інвалідністю")
  - https://mod.gov.ua/bezbariernist (Barrier-free language guide, Довідник безбар'єрності)
  - https://developers.google.com/youtube/data/reference/rest/v3/i18nLanguages/list (YouTube language list endpoint; "uk" entry not directly verified)
overall_confidence: medium
native_review_recommended: true
native_reviewed: false
---

# Ukrainian (우크라이나어): English -> Ukrainian translation profile

## 1. Target variety and audience
- Standard Ukrainian, Cyrillic, current orthography (Pravopys 2019, mandatory since the transition ended in 2024). One national standard; no regional variant is chosen.
- Ukrainian is a separate language from Russian, not a variant of it. Many viewers are bilingual, and since 2022 Russian-sounding Ukrainian (surzhyk, Russianisms) reads as careless or politically tone-deaf. Audience: Ukraine plus a large diaspora (Poland, Germany, Czechia, Canada). Never fall back to Russian words, spellings or Russian-specific cultural frames.

## 2. Register and address
- T/V system: "ти" (singular intimate) / "ви" (plural, and polite singular). English "you" shows neither.
- Creator -> audience: plural "ви" ("друзі", "друзі мої") is automatic and friendly, not formal. Lowercase "ви" in subtitles (capital "Ви" is letter/document style).
- People in the video, from context-pack cues: peers, close friends, siblings, partners, adult to child -> "ти". Clear upward age/status gap, strangers, service roles, teacher/boss, deferential honorifics in the original -> "ви". Speaker to own parents: "ти" is the modern urban default; "ви" to parents exists in traditional/rural speech and can be used if the pack shows strong deference (confidence: low).
- Ukrainian has a living vocative case, and formal address uses "пане / пані + name" ("пане Іване"). Use "пане/пані" only where the pack shows formal title-plus-name address; otherwise first name. One form per speaker pair for the whole video; switch only where the pack shows the relationship changing, and log it.

## 3. Pronouns, gender and number
- Past tense and short adjectives mark gender in the singular: "я втомився" (m) / "я втомилася" (f). Masculine past ends in "-в" ("зробив", "казав"), never Russian "-л" ("зробил" = surzhyk). Take speaker gender from the context pack; never default to masculine for a female creator.
- Polite "ви" to one person: verb plural ("ви були"), noun/full adjective by real gender ("ви така добра").
- Feminitives are normative (Pravopys 2019) and common in modern media: "блогерка", "авторка", "лікарка", "експертка". Use them for a woman when the pack shows she is female; masculine profession nouns for a woman now read dated (confidence: medium).
- Partly pro-drop: subject pronouns can drop in quick dialogue ("Прийшла. Сіла."), but keep them where gender or person would become unclear.
- Singular "they"/unknown gender: no neutral pronoun. Rewrite with present tense, "ця людина", or impersonal forms ("мені було сумно" instead of "я був сумний"). If impossible, add to the specialist's list. No invented neutral forms.

## 4. English -> Ukrainian contrasts (core)
1. **Russianisms and surzhyk (highest risk for AI output).** Cause: models trained on far more Russian produce Russian words and constructions with Ukrainian endings. Examples (wrong -> right): "приймати участь" -> "брати участь" (take part); "на протязі дня" -> "протягом дня" (during the day); "слідуючий" -> "наступний" (next); "любий варіант" -> "будь-який варіант" (any option; "любий" = dear); "вибачаюсь" -> "перепрошую / вибачте" (sorry); "являється" -> "є" (is); "співпадає" -> "збігається" (coincides); "по крайній мірі" -> "принаймні" (at least); "получати" -> "отримувати" (receive); "я считаю" -> "я вважаю" (I think); "бувший" -> "колишній" (ex). Prevention: back-checker scans every block for Russian lexemes; when a word "sounds Russian", choose the native Ukrainian one.
2. **Interlingual false friends with Russian.** Same form, different meaning: "неділя" = Sunday (Russian неделя = week; "week" = "тиждень"); "час" = time (Russian час = hour; "hour" = "година"); "година" = hour (not "year"); "лікувати" = treat; "питати" = ask. Ex.: "an hour" -> "година", "a week ago" -> "тиждень тому". Prevention: check every time word.
3. **Script contamination.** Ukrainian uses і, ї, є, ґ and the apostrophe; it has no ы, э, ъ, ё. Ex.: "м'ясо" (meat), "п'ять" (five), "сім'я" (family) need the apostrophe (straight ' per Netflix). Latin "i" inside Cyrillic words breaks search and fonts. Prevention: reject any ы/э/ъ/ё; check і (U+0456) and ї are Cyrillic.
4. **Speaker gender in past tense** (see section 3). Ex.: "I cried so much" -> "Я так плакала" (f) / "плакав" (m).
5. **ти / ви choice.** Ex.: "Can you help me?" -> "Допоможеш?" (ти) / "Чи не могли б ви допомогти?" (ви). Prevention: section 2 mapping; one form per pair.
6. **Euphony alternation у/в, і/й, з/із/зі** (Ukrainian-specific; Russian has no equivalent rule). Choice depends on surrounding sounds: "він у Сеулі" (after consonant) / "вона в Сеулі" (after vowel); "мама й тато" / "брат і сестра". Prevention: apply after each sentence is final; a wrong form is a visible non-native marker.
7. **Vocative case.** English names and "bro, dude, mom" are uninflected; Ukrainian addresses people in the vocative: "Мамо!", "Друже", "Олено, дивись!". Korean names in address: keep the nominative unless the form declines naturally (confidence: low). Prevention: every direct address gets a vocative check.
8. **Verbal aspect.** English simple past/imperative hide it. Ex.: "Did you watch it?" -> "Ти дивився?" (ever) vs "Ти подивився?" (finished); "Sit down" -> "Сідай" (friendly) vs "Сядь" (blunt). Future can be synthetic: "робитиму" (I'll be doing) = "буду робити". Prevention: decide from intent.
9. **No articles.** Ex.: "A guy came up to me" -> "До мене підійшов якийсь хлопець"; "the guy" -> "той хлопець" or word order. Never "один" for "a" by default.
10. **Korean names: not copied from Russian.** No unified Ukrainian standard exists (KNU bulletin source); Russian Kontsevich forms must be re-spelled because Russian "и" = Ukrainian "і": "Ким" -> "Кім", "Ли" -> "Лі", "Чимин" -> "Чімін" (confidence: medium). Order: Glossary > established Ukrainian media/fandom form > Kontsevich adapted to Ukrainian letters. Male consonant-final surnames decline ("з Кімом"), female ones do not ("з Кім").
11. **English false friends.** "actually" -> "насправді" (not "актуально" = relevant); "accurate" -> "точний" (not "акуратний" = neat); "magazine" -> "журнал" (not "магазин" = shop); "sympathetic" -> "співчутливий" (not "симпатичний" = good-looking); "realize" -> "усвідомити" (not "реалізувати"); "decade" -> "десятиліття" (not "декада" = ten days).
12. **Function calques.** "I'm so excited!" -> "Я так чекаю!" / "Не можу дочекатися!" (not "збуджена" = aroused); "That makes sense" -> "Логічно / Зрозуміло"; "Take your time" -> "Не поспішай".
13. **Particles carry English intonation.** "I told you!" -> "Я ж казала!"; "Come on, try it" -> "Ну спробуй же"; "Is it really that bad?" -> "Хіба це так погано?"; "таки" = "after all" ("Я таки прийшла"). Max one per line.
14. **Numeral-noun agreement.** "1 рік / 2 роки / 5 років / 21 рік"; "a million views" -> "мільйон переглядів". Check every number + noun.
15. **Culture references.** Won: "10 000 вон", no conversion. Korean terms ("кімчі", "оппа") only if the pack marks fandom context; otherwise translate the relationship ("старший брат"). Ukraine-related place names in Ukrainian form: "Київ", "Харків", "в Україні" (never "на Україні").

## 5. Idiom, humor, slang, profanity
- Translate the effect: "piece of cake" -> "простіше простого"; "I'm dead" (laughing) -> "Я помираю (зі сміху)".
- Profanity (Netflix: never censor, match severity; avoid extreme words starting with х, п, ї, б or use very sparingly). Ukrainian-flavored mild/medium swears preferred over Russian mat: "damn" -> "дідько / трясця"; "shit" -> "бляха" (mild) / "лайно" (literal); "fuck!" as exclamation -> "курва!" / "бляха-муха!" by intensity; strongest mat only where the pack marks very strong swearing (mapping confidence: medium).
- Loanwords that stay: "лайк", "підписка", "стрім", "влог", "контент", "окей"; Latin-script brand and group names undeclined ("Я люблю BTS").
- Slang: avoid Russian youth slang and Russian memes; prefer neutral colloquial Ukrainian.

## 6. Sensitive terminology (flag only; never decide publication)
- War/politics: "повномасштабне вторгнення", "війна" (English literal). "Друга світова війна", not "Велика Вітчизняна". Writing "росія" lowercase appears in some Ukrainian media but is not orthographic standard: use "Росія" and flag if the English is charged.
- Disability: "людина з інвалідністю" (state guidance; avoid "інвалід"), "людина з синдромом Дауна".
- LGBT: "гей", "лесбійка", "бісексуал(ка)", "трансгендерна людина", "камінг-аут"; avoid "гомосексуаліст" (medicalized).
- Ethnicity: "роми" preferred over "цигани" (confidence: medium).
- Language itself: never call Ukrainian a dialect; never render "Ukrainian" as "малоросійський".

## 7. Typography and numbers (Netflix Ukrainian guide unless noted)
- Quotes « » without inner spaces; nested " ". Titles of works in « », not italics; titles left in English take no quotes.
- Two speakers: hyphen WITHOUT a space at line start ("-Де ти?"). Em dash with spaces inside text ("Моя мама — лікарка"); en dash without spaces in ranges ("1–2 дні").
- Ellipsis: single "…" (U+2026).
- Numbers: one to ten as words; numerals above ten; number starting a sentence spelled out. Thousands with a space ("1 400"); decimal comma ("3,14"); currency after number with space ("1 500 $"); "68 %" with a space (no space when adjectival: "20%-ва"); "№ 14". Centuries in Roman ("XIX ст."). Dates: "4 лютого 1978 року"; numeric "08.11.2026" (common practice; confidence: medium). 24-hour time "15:30". Metric units.
- Apostrophe: straight ' (U+0027).
- Lowercase months, weekdays, languages, nationalities ("корейська", "у понеділок"). Acronyms without periods.
- Line breaks: keep adjective + noun, first name + surname, verb + auxiliary/negation "не"; keep short prepositions (в, у, з, до, на) and conjunctions (і, й, а) with the following word; number with unit.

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
  direction: ltr
  no_space_script: false
  line_break_rules:
    - usually one line; two lines only when the text exceeds 42 characters
    - break after punctuation, before conjunctions or before prepositions
    - keep adjective with noun, first name with surname, verb with auxiliary, reflexive pronoun or negation
    - bottom-heavy; never leave one or two words alone on the top line
    - two speakers - one per line, each line starts with "-" and no space
  source: https://partnerhelp.netflixstudios.com/hc/en-us/articles/115002229068-Ukrainian-Timed-Text-Style-Guide
  confidence: high
```
- 17 CPS is the Netflix adult value (children 13). Durations from Netflix general requirements (https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617). count_spaces follows the project convention (confidence: medium on that key).

## 9. YouTube
- Language "Ukrainian", code "uk" (matches language-config.md). Korean UI label expected "우크라이나어". Neither label was checked inside YouTube Studio in this session; the i18nLanguages entry was not retrieved. No regional variants. Encoding UTF-8 (CP1251 mismatches break і, ї, є, ґ).

## 10. Quality red flags
- Any Russian letter (ы, э, ъ, ё) or Russian word; surzhyk forms ("шо" outside deliberate slang, "вибачаюсь", "являється", "-л" masculine past); "на Україні".
- Interlingual traps: "неділя" for week, "час" for hour.
- Korean names copied from Russian spelling ("Ким", "Ли").
- Missing apostrophe ("пять"); Latin i/ï homoglyphs.
- Wrong euphony (у/в, і/й), missing vocative, wrong gender in past tense, ти/ви drift, capital "Ви".
- English calques ("збуджена" for excited, "актуально" for actually); article calques.
- Typography: "..." instead of "…", "- " with space for speakers, missing space in "68 %".
- Back-checker and specialist must check: Russianisms block by block, speaker/addressee gender, address consistency, name spelling, profanity level.

## 11. Default decisions for the language-specialist
- Audience: plural "ви"; peers/family/partners/children "ти"; upward hierarchy, strangers, service "ви".
- Unknown gender: rewrite to avoid gendered forms; if impossible, masculine and flag (intent_flag if intent-relevant).
- Women's professions: feminitive when the person is known female.
- Doubt between a Russian-looking and a native Ukrainian word: native Ukrainian.
- Names: Glossary > established Ukrainian form > Kontsevich respelled with Ukrainian letters.
- Profanity: same intensity, Ukrainian mild/medium swear first; mat only at top intensity.
- Politics/identity: neutral term from section 6, flagged.

## 12. Confidence and limits
- Subtitle limits: high (Netflix Ukrainian guide fetched 2026-11-08); count_spaces from project convention (medium).
- Native review recommended for: "ви" to parents; vocative of Korean names; Korean name spellings ("Кім", "Чімін"; no national standard); profanity mapping at middle intensities; "роми" preference; numeric date format; feminitive default.
- YouTube Studio labels ("Ukrainian", "우크라이나어") not verified in Studio.
- The Russianism list is drawn from standard prescriptive usage and the cited general sources; individual entries were not each verified against an academic dictionary in this session (confidence: medium).
