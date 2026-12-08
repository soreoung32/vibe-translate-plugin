---
language: Bulgarian
language_ko: 불가리아어
language_code: bg
profile_file: bulgarian (불가리아어).md
rank_tier: 4 (see multi-language-reference/language-config.md; variety: standard Bulgarian, Cyrillic)
created: 2026-11-09
sources:
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/115002941367-Bulgarian-Timed-Text-Style-Guide (Netflix Bulgarian guide, fetched 2026-11-09: 42 chars, 2 lines, 17 CPS adult / 13 children; „ “ or “ ” used consistently; U+2026; hyphen + space on 2nd speaker line only; 1-10 in words; decimal comma; space thousands separator from 5 digits; 24-hour time; names transliterated into Cyrillic; г-н, г-жа, д-р; acronyms without periods; formal pronouns not capitalized; never censor, match severity; reference: Official Orthographic Dictionary, BAN 2012)
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617 (Netflix general requirements: min 5/6 s, max 7 s per event)
  - https://en.wikibooks.org/wiki/False_Friends_of_the_Slavist/Russian-Bulgarian (Russian-Bulgarian false friends: неделя, стол, маса, булка, гора, дума, диня, майка, година, страна)
  - https://bg.wikipedia.org/wiki/Ким_Чен_Ун (Bulgarian usage for Korean names: "Ким Чен Ун", with note "правилно произношение: Ким Чон Ън"; "Пхенян")
  - https://trade.ec.europa.eu/access-to-markets/en/news/bulgaria-adopts-euro-1-january-2026 (euro replaced the lev on 1 January 2026)
  - https://www.searchapi.io/docs/parameters/youtube-transcripts/lang (YouTube transcript language list: "bg" = Bulgarian)
overall_confidence: medium
native_review_recommended: true
native_reviewed: false
---

# Bulgarian (불가리아어): English -> Bulgarian translation profile

## 1. Target variety and audience
- Standard literary Bulgarian (книжовен език) as codified by the Official Orthographic Dictionary (BAN 2012), Cyrillic only. Viewers: Bulgaria and the diaspora; colloquial creator speech is fine, but no regional dialect forms (e.g. western "я" / eastern "е" variation in spoken "бели/бяли") beyond the standard.
- Bulgarian Cyrillic is NOT Russian Cyrillic: no ы, э, ё; "ъ" is a full vowel used mid-word ("съм", "път"); "щ" = [sht]. Any of ы/э/ё in the file is an error.

## 2. Register and address
- English "you" hides **ти** (singular informal) vs **вие** (plural and polite singular). Netflix: do not capitalize formal pronouns -> "вие", not "Вие".
- Polite agreement: verb and l-participle plural ("Вие сте били там?" Were you there?); predicate adjective/noun usually singular with the person's gender ("Вие сте прав / права" You are right) (confidence: medium).
- Creator -> audience: plural "вие" with friendly imperatives: "Пишете ми в коментарите", "Абонирайте се". "Уважаеми зрители" sounds like TV news.
- Mapping cues from the context pack: peers, friends, family, partners, adult to child -> ти. Strangers, staff, teachers, bosses, clearly deferred-to elders -> вие. Fix one form per pair in the decision log; switch only where the pack shows a change ("Да си говорим на ти" = let's use ти).

## 3. Pronouns, gender and number
- Past forms are gendered l-participles: "бил/била съм" (I have been), "казал/казала си" (you said); adjectives too: "уморена съм" (I'm tired, f). English "I was so scared" forces speaker gender ("Толкова се изплаших" avoids it in the aorist, which is ungendered in 1st/2nd person). Take gender from the pack.
- Plural participles have no gender ("бяхме уморени"): mixed groups are easy; singular unknown gender is not.
- Pro-drop: "Бях вкъщи", not "Аз бях вкъщи". Overt "аз/ти" = contrast or emphasis.
- Singular "they" / unknown gender: no neutral pronoun. Prefer aorist 1st/2nd person, present tense, "човекът", or impersonal "Беше ми трудно". Otherwise masculine + specialist question list.

## 4. English -> Bulgarian contrasts (core)
1. **Postposed definite article.** "the phone" -> "телефонът" (full form, subject) / "телефона" (short form, object or after preposition): "Телефонът ми падна" (My phone fell), "Видях телефона" (I saw the phone). With adjectives the article attaches to the first word: "новият телефон". Prevention: check every masculine singular noun; full/short-article errors are the most visible AI mistake.
2. **ти / вие choice.** "Can you help me?" -> "Можеш ли да ми помогнеш?" / "Можете ли да ми помогнете?" Prevention: section 2; decision log.
3. **Evidential (renarrative) mood.** Bulgarian marks hearsay: "Той бил в Сеул" (He was in Seoul, reportedly) vs "Той беше в Сеул" (I know/saw). English "apparently / I heard / they say" -> renarrative or "уж", "май"; witnessed events -> plain past. Admirative surprise: "Ама ти си бил умен!" (Wow, so you're actually smart!). Prevention: decide from intent (was the speaker there?); never use renarrative forms for the speaker's own experience.
4. **Aorist vs imperfect vs perfect.** "Yesterday I went" -> "Вчера отидох" (aorist); "I've been to Korea" -> "Бил съм в Корея" (perfect, experience); background "I was working when..." -> "Работех, когато…" (imperfect). English present perfect does not map one-to-one. Plus aspect: "прочетох" (finished) vs "четях" (was reading).
5. **No infinitive.** "I want to go" -> "Искам да отида"; "I can't sleep" -> "Не мога да спя". Future "ще" + present: "Ще дойда"; negative future "Няма да дойда" (I won't come), never "Не ще".
6. **Clitic placement and doubling.** Clitics never start a clause: "Казах му" (I told him), not "Му казах"; "Не му казах". Topicalized objects are doubled: "Тази песен я обожавам" (I love this song), "Мен ме е страх" (I'm scared). Prevention: read each clause aloud for clitic order (ще/не + dative + accusative + съм forms).
7. **Russianisms and Russian false friends (high risk).** Bulgarian "неделя" = Sunday (week = "седмица"); "стол" = chair (table = "маса"); "булка" = bride; "гора" = forest (mountain = "планина"); "дума" = word; "диня" = watermelon (melon = "пъпеш"); "майка" = mother; "година" = year; "страна" = side or country. Use "какво" (not "что"), "сега" (not "сейчас"), "да" + present (not an infinitive). Prevention: scan every file for Russian words and letters.
8. **English false friends.** "actually" -> "всъщност" ("актуално" = current); "eventually" -> "накрая" ("евентуално" = possibly); "sympathetic" -> "съчувстващ" ("симпатичен" = likeable); "magazine" -> "списание" ("магазин" = shop); "fabric" -> "плат" ("фабрика" = factory); "preservative" -> "консервант" ("презерватив" = condom); "chef" -> "готвач" ("шеф" = boss).
9. **Numerals.** Masculine non-person nouns after numbers take the count form: "два телефона", "5 часа". Male or mixed persons use personal numerals: "двама приятели", "петима души". Check every number + noun.
10. **Particles carry English intonation.** "You know?" / "right?" -> "нали?"; "Come on!" -> "Хайде де!" / "Айде!"; "Really?" -> "Сериозно?"; "I guess" -> "май"; "Hey dude" -> "Абе, пич". "бе", "ма", "де" are very colloquial; max one per line.
11. **Vocative.** "мамо", "тате", "братле", "Иване". Korean names stay in the base form ("Минджи, ела").
12. **Proper nouns in Cyrillic.** Netflix: transliterate names into Cyrillic. English names phonetically: "Джон", "Шекспир". Korean: established forms follow a Russian-based system ("Ким Чен Ун", "Пхенян", "Сеул"; Bulgarian Wikipedia notes the pronunciation "Ким Чон Ън", with "ъ" for 으/어) (confidence: low). Order: Glossary > established Bulgarian form (places) > Glossary/terminology table for persons; else flag. Platforms and brands stay Latin ("YouTube", "Instagram") (confidence: medium).
13. **Calques.** "It makes sense" -> "Има смисъл"; "I'm so excited!" -> "Нямам търпение!"; "That's crazy" -> "Лудост!"; "Take care" -> "Пази се". Currency: no conversion ("10 000 вона"); Bulgaria uses the euro since 1 January 2026 ("евро", not "лева", for present-day prices).

## 5. Idiom, humor, slang, profanity
- Translate the effect: "piece of cake" -> "фасулска работа"; "I'm dead" (laughing) -> "Умирам от смях"; "No way!" -> "Няма начин!" / "Абе, стига!".
- Profanity: Netflix: never censor; match severity. Scale (confidence: medium): mild "по дяволите", "мамка му" < medium "лайна", "шибан" < strong "мамка ти", "да ти еба…", "путка". Defaults: "damn" -> "по дяволите"; "shit!" -> "мамка му!" / "лайна!"; "fuck!" -> "майната му!" only at matching force (confidence: low).
- Accepted loanwords: "окей", "лайк", "готино" (cool, native slang), "влог", "стрийм", "фен", "ютубър" (confidence: medium).

## 6. Sensitive terminology (flag only; never decide publication)
- Roma: "роми" (neutral); "цигани" is common but considered pejorative by many.
- Macedonia/Macedonian language and identity, "турско робство" vs "османско владичество", and the Turkish minority are politically loaded; mirror the English and flag.
- LGBT+: "гей", "лесбийка", "транс човек"; "педал" is a slur; "джендър" is politically loaded in Bulgarian debate (confidence: medium).
- Disability: "хора с увреждания" (official); "инвалид" outdated in neutral use (confidence: medium).
- Race: "негър" offensive; "чернокож" neutral (confidence: medium).

## 7. Typography and numbers (Netflix Bulgarian guide unless noted)
- Quotes „ “ (Bulgarian; Netflix also accepts “ ” if consistent); nested quotes also double. Titles in quotes, not italics.
- Two speakers: hyphen + space on the second speaker's line only ("Къде си?" / "- Вкъщи."); one speaker per line. This overrides the generic both-lines dash.
- Ellipsis "…" (U+2026); mid-sentence start "…и после" (no space).
- Numbers: one to ten in words, above ten numerals. Decimal comma "2,35"; space separator from five digits "10 000". 24-hour time ("14:30") (format confidence: low).
- Dates "9.11.2026 г."; years followed by "г." ("през 2026 г.") (confidence: medium, not in Netflix guide). Months, weekdays, nationality adjectives AND inhabitant nouns lowercase: "корейски", "кореец", "понеделник".
- "ѝ" (her, U+045D) must be distinguished from "и" (and): "Казах ѝ" (I told her). Never write "й" for it (confidence: medium).
- Hyphen in comparatives: "по-добре", "най-хубаво" (never a space).
- Abbreviations "г-н", "г-жа", "д-р"; acronyms without periods ("САЩ").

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
    - one line unless the text exceeds 42 characters
    - bottom-heavy pyramid; never leave one or two words on the top line
    - break after punctuation or before conjunctions and prepositions
    - keep "ще", "не", "да" and clitics (ми, му, я, го, се, съм) on the line of their verb
    - do not split adjective + noun, number + unit, first name + surname, "по-"/"най-" + word
    - two speakers - hyphen + space on the second line only
  source: https://partnerhelp.netflixstudios.com/hc/en-us/articles/115002941367-Bulgarian-Timed-Text-Style-Guide
  confidence: high
```
- 42 / 2 / 17 from the Netflix Bulgarian guide (fetched 2026-11-09); durations from Netflix general requirements. count_spaces follows project convention (medium).

## 9. YouTube
- Language "Bulgarian", code "bg" (language-config.md; YouTube transcript language list confirms "bg"). Korean UI label expected "불가리아어" (not verified in Studio). No script variants. Encoding UTF-8 (Windows-1251 mismatches break Cyrillic; "ѝ" is outside Windows-1251).

## 10. Quality red flags
- Wrong full/short article ("телефона падна"); missing article.
- Russian words, letters (ы э ё) or infinitives; Russian false friends (item 7).
- Clitic at clause start; missing doubling where topicalized.
- Renarrative forms for the speaker's own experience, or plain past for hearsay.
- Masculine participles for a female speaker/addressee; capitalized "Вие".
- "й" instead of "ѝ"; "по добре" without hyphen; Latin look-alike letters (a, o, e, c, p) mixed into Cyrillic words.
- Profanity force shifted. Back-checker and specialist must check: article form, gender agreement, address form, evidentiality, Russianisms, name forms.

## 11. Default decisions for the language-specialist
- Audience: plural "вие". Peers, family, partners, children: "ти". Strangers, service roles, upward hierarchy: "вие" (lowercase) with plural participle.
- Unknown gender: rephrase (aorist, present, impersonal); else masculine + flag (intent_flag if intent-relevant).
- Evidentiality: plain indicative unless the English marks hearsay or surprise.
- Names: Glossary > established Bulgarian Cyrillic form > Glossary/terminology table for persons; else flag. Brands stay Latin.
- Profanity: same force; "путка / да ти еба" only at top intensity.

## 12. Confidence and limits
- Subtitle limits: high (Netflix Bulgarian guide). count_spaces: medium.
- Native review needed (low/medium): polite-вие agreement with adjectives; Korean name transcription (Russian-based vs pronunciation-based "ъ"); brands in Latin vs Cyrillic; profanity scale and defaults; loanword spellings; "джендър" and other sensitive terms; date "г." and time format; "ѝ" usage in subtitles; YouTube Korean UI label.
- The BAN Orthographic Dictionary itself was not opened; grammar items rest on standard descriptions, not a cited grammar.
