---
language: Hebrew
language_ko: 히브리어
language_code: he (YouTube legacy code: iw)
profile_file: hebrew (히브리어).md
rank_tier: see multi-language-reference/language-config.md
created: 2026-11-08
sources:
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/220636427-Hebrew-Timed-Text-Style-Guide (Netflix Hebrew Timed Text Style Guide: 42 chars/line, 17 CPS adult, 2 lines, U+2026 ellipsis, no italics, number rules, Academy spelling)
  - https://www.languagesunlimited.com/netflix-timed-text-style-guide/ (Netflix general requirements: min 5/6 s, max 7 s per event)
  - https://backlothelp.netflix.com/hc/en-us/articles/215758617 (Netflix Timed Text General Requirements)
  - https://www.searchapi.io/docs/parameters/youtube-transcripts/lang (third-party YouTube transcript API listing "iw" for Hebrew)
  - https://developers.google.com/youtube/v3/docs/i18nLanguages (YouTube i18n language resource)
  - https://en.wikipedia.org/wiki/Hebrew_punctuation (geresh, gershayim, maqaf; cites the Academy's punctuation rules)
  - https://en.wikipedia.org/wiki/Geresh
  - https://hebrew-academy.org.il (Academy of the Hebrew Language: spelling without niqqud, punctuation)
  - https://hebrewatthecenter.org/wp-content/uploads/2023/08/Resource-Hebrew-gender.pdf (gender-inclusive Hebrew options)
  - https://write.as/meemsaf/the-nonbinary-hebrew-project-and-nonbinary-israeli-hebrew (Israeli nonbinary usage vs Nonbinary Hebrew Project)
overall_confidence: medium
native_review_recommended: true
native_reviewed: false
---

# Hebrew (히브리어): English -> Hebrew translation profile

## 1. Target variety and audience
- Modern Israeli Hebrew, standard spoken-informal register, written **without niqqud** (vowel points) in full spelling (ktiv male) per the Academy of the Hebrew Language rules, as the Netflix Hebrew guide requires. Right-to-left.
- Audience: mainly Israel (secular and religious viewers, Russian- and Arabic-speaking Israelis reading Hebrew as L1/L2), plus diaspora Jews who read Hebrew as a second language. Write plain contemporary Israeli Hebrew, not biblical or liturgical style.

## 2. Register and address
- Hebrew has **no T/V distinction**: אתה / את is used to everyone, including elders and strangers. Politeness comes from vocabulary, softeners (בבקשה, אם אפשר, תגיד לי), and titles (מר, גברת, ד"ר) rather than pronouns.
- Default for creator-to-viewer talk: direct, warm spoken Israeli Hebrew. Israeli norms are low-distance; English indirect politeness ("I was wondering if you might...") rendered literally sounds stiff or ironic.
- Register is signalled by **grammar choices**, not pronouns:
  - possession: אמא שלי (spoken) vs אמי (literary/formal). Default: של + pronoun.
  - imperative: spoken Hebrew uses the future form as command (תשב, תבוא); the morphological imperative (שב, בוא) is curt or formal except common verbs (בוא, תן, קח, שים לב).
  - vocabulary: כן/לא, ממש, סבבה vs literary אכן, מאוד, בסדר גמור.
- Mapping cues from the context pack: respect/hierarchy (elder, teacher, boss) -> add title or softener, avoid slang and curt imperatives, keep אתה/את; intimacy (close friend, sibling) -> slang, nicknames, אחי / אחותי, clipped forms; formal announcements -> literary possessive suffixes and fuller syntax.

## 3. Pronouns, gender and number
- "You" has four forms: אתה (m sg), את (f sg), אתם (m/mixed pl), אתן (f pl). Verbs, adjectives and **present-tense verbs** agree in gender and number with the subject.
- Present tense marks gender and number but not person, so the subject pronoun is **required** in the present (אני אוהב), but normally dropped in 1st/2nd person past and future (אהבתי, תראו).
- The speaker's gender appears in almost every present-tense first-person sentence: "I think" -> אני חושב (m) / אני חושבת (f). Take it from the context pack (speaker profile); if unknown, use the past tense or an impersonal construction (נראה לי "seems to me") and put it on the specialist's list.
- Addressing viewers: default אתם (masculine plural = generic). Written inclusive forms with slash (צפיתם/ן) exist but cost characters and are ideologically marked; use only if the pack says the creator addresses a female or gender-diverse audience (confidence: low).
- Singular "they" / nonbinary: Hebrew has no established neutral pronoun. Options: the person's name, rephrasing, or the form the person uses (some Israeli nonbinary people mix forms; the "-eh" Nonbinary Hebrew Project forms are diaspora-oriented and rare in Israel). Never default to masculine for a nonbinary person; flag.

## 4. English -> Hebrew contrasts (core)
1. **Speaker gender in present-tense verbs.** Cause: English "I'm so excited" is unmarked. Example: אני כל כך מתרגש / מתרגשת ("I'm so excited", m/f). Prevention: resolve speaker gender from the pack before writing any present tense.
2. **Addressee gender and number.** Example: "Did you see that?" -> ראית? (m) / ראית? (f, same spelling, different vowels!) / ראיתם? (pl). Unpointed 2nd-person singular past is ambiguous in writing; add את/אתה only if needed. Prevention: decide viewer (pl) vs one person from the intent file.
3. **Tense system: no progressive or perfect.** Cause: Hebrew has past/present/future only. "I've been doing this for five years" -> אני עושה את זה כבר חמש שנים (present + כבר), NOT עשיתי את זה חמש שנים (implies it stopped). Prevention: map English perfect-continuous to present + כבר / מאז.
4. **"Have" and "there is" agree with the possessed thing in the past/future.** "I had a problem" -> הייתה לי בעיה (fem. בעיה), not היה לי בעיה (common colloquial error). Prevention: agree היה/הייתה/היו with the noun.
5. **Definiteness, construct state and the object marker את.** "the school" -> בית הספר (article on the second noun of smichut); "I saw the video" -> ראיתי את הסרטון (את before a definite direct object, no English equivalent). Indefinite "a" is omitted. Prevention: check ה placement and את on every definite object.
6. **Attached prefixes (ו, ה, ב, כ, ל, מ, ש).** These one-letter words attach to the next word. Before Latin script or digits they take a hyphen: ב-2020, ל-YouTube. Prevention: never break a line after a prefix; keep the hyphenated form.
7. **Number-noun gender polarity.** Counting words take the "opposite-looking" form: שלושה ילדים ("three boys") / שלוש ילדות ("three girls"). Spoken Israeli Hebrew often uses feminine for everything; subtitles use the normative form. Prevention: check every spelled-out number 1-10.
8. **Unpointed spelling ambiguity.** Without niqqud, ספר = book / barber / counted / told. Prevention: follow the Academy full-spelling rules (extra ו / י) consistently, as Netflix requires; choose context that disambiguates; never add niqqud except to resolve a real ambiguity.
9. **English calques.** "At the end of the day" -> בסופו של דבר, not בסוף היום (literal: at evening). "Makes sense" -> הגיוני / יש בזה היגיון; עושה שכל is widespread but criticized as a calque (confidence: low). "Take a picture" -> לצלם (not לקחת תמונה). Prevention: translate the function.
10. **Transliteration of names.** Geresh marks sounds Hebrew letters lack: ג' = j (ג'סיקה Jessica), צ' = ch (צ'רלי Charlie), ז' = zh, ת' = th. Vowels are written with ו / י / א: "Seoul" -> סיאול, "Kim" -> קים. Prevention: use the glossary; otherwise the common Israeli spelling (Hebrew Wikipedia form); one spelling per name per video.
11. **Loanwords and brand names.** Many English tech/social terms are normal in Hebrew script: לייק, פידבק, ספוילר, סטורי, אינסטגרם, יוטיוב. Keep Latin script only for brands written that way on screen or acronyms like FBI (Netflix allows this when space is tight). Prevention: prefer Hebrew-script loans; mixed Latin text triggers bidi issues (item 13).
12. **Religious formulas from English.** "Oh my God" -> וואו / אלוהים אדירים / אוי אלוהים by strength; "Thank God" -> תודה לאל / ברוך השם (the latter marks a religious speaker); "Bless you" (sneeze) -> לבריאות. Prevention: choose by the speaker's religiosity in the pack; default secular.
13. **Bidi display.** Latin words, digits or punctuation at the start or end of an RTL line can render on the wrong side (e.g. "?" appearing at the right of a line ending with "YouTube"). Prevention: add U+200F (RLM) after line-final punctuation that follows Latin/digits; avoid starting or ending a line with Latin text.
14. **Length.** Hebrew without vowels and with attached prefixes is usually shorter than English in characters (estimated, confidence: low). Do not pad; but agreement endings (ים, ות) and את can add length in long noun phrases.

## 5. Idiom, humor, slang, profanity
- Israeli slang is rich and partly from Arabic/Yiddish: סבבה (cool/okay), יאללה (come on), אחלה (great), וואלה (really?), חבל על הזמן (amazing, lit. "a waste of time"), פדיחה (embarrassment). Use when the pack marks casual/friendly tone; avoid in formal or respectful contexts.
- Profanity: everyday Hebrew swearing often uses Arabic loans (כוס אמק, יא בן זונה; strong) or Russian loans; milder: לעזאזל, חרא, אוף, שיט (widely used English loan). Match intensity; "fuck" as an interjection -> often פאק (loan, mid-strong); keep the creator's strength, never escalate to sexual Arabic curses without strong-intensity intent. Mark native_review on any strong swear.
- Puns rarely transfer; keep the joke's function, flag if lost.

## 6. Sensitive terminology
- LGBTQ: הומו, לסבית, ביסקסואל/ית, טרנסג'נדר/ית, א-בינארי/ת, להט"ב (LGBT). הומו is neutral in Israeli usage; avoid slurs like קוקסינל and outdated medical הומוסקסואליות in casual speech only if the speaker did not intend it.
- Disability: prefer אנשים עם מוגבלות; avoid מפגר (slur).
- Religion: "Jesus" -> ישו (standard Israeli/Jewish usage) vs ישוע (Christian usage). "God" -> אלוהים; some religious writers avoid the full word (אלוקים, ה'); default אלוהים unless the pack indicates a religious speaker.
- Politics (flag, do not decide): West Bank -> הגדה המערבית vs יהודה ושומרון vs השטחים; Arab citizens: ערביי ישראל vs פלסטינים אזרחי ישראל; Gaza, Jerusalem status; "Holocaust" -> השואה. Use the most neutral descriptive term and flag.

## 7. Typography and numbers
- Digits: Western 0-9. Decimal point ".", thousands ",". Dates DD.MM.YYYY or DD/MM/YY (day first). Netflix: spell out 1-10, numerals above 10, spelled-out number at sentence start; may break for space. Convert to metric unless the unit matters; write currency names (דולר, וון) rather than symbols.
- Acronyms: gershayim before the last letter (ד"ר, צה"ל, להט"ב); abbreviations with geresh (פרופ'). Use ASCII " and ' (standard keyboard practice) unless the font is known to support ״ ׳ (confidence: low).
- Quotation marks: double " " for quotes, single ' ' inside (Netflix). Ellipsis: single character … (U+2026). No italics (Netflix).
- Dialogue: per project rule, each speaker line starts with a hyphen; Netflix Hebrew style is hyphen without space ("-מה?"). In RTL it displays at the right.
- No capital letters in Hebrew; emphasis cannot use capitals or italics, use word choice.
- Punctuation is placed logically (end of the sentence in memory order); add U+200F where bidi may move it (section 4, item 13).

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
    - one line unless over 42 characters; break at a logical or grammatical point
    - prefer bottom-heavy shape but do not leave one or two words on the top line
    - never break after a one-letter prefix (ו ה ב כ ל מ ש) or inside a hyphenated prefix + Latin/number (ב-2020)
    - do not separate a smichut pair, את from its object, a number from its noun, or a preposition from its object
    - bidi marks (U+200E / U+200F) are invisible and not counted
  source: https://partnerhelp.netflixstudios.com/hc/en-us/articles/220636427-Hebrew-Timed-Text-Style-Guide (lines, chars, CPS); durations from Netflix general requirements https://www.languagesunlimited.com/netflix-timed-text-style-guide/
  confidence: high
```
- Counting of spaces/punctuation follows the Netflix general practice (not stated explicitly in the Hebrew guide; confidence: medium).

## 9. YouTube
- YouTube Studio (English UI): "Hebrew". Korean UI: presumably "히브리어" (not verified).
- Code: YouTube still uses the legacy ISO 639-1 code **iw** for Hebrew in caption/transcript endpoints (third-party API docs list iw; not confirmed in official YouTube caption docs; confidence: medium). The modern code is he. Uploading via Studio needs no code: choose "Hebrew" in the language list. If a tool requires a code, try iw first, then he.
- File: UTF-8 SRT. Test one upload for bidi display of punctuation and Latin words.

## 10. Quality red flags
- Speaker or addressee gender wrong or inconsistent between blocks; generic masculine applied to a known woman or nonbinary person.
- English perfect/progressive copied literally (wrong aspect); היה/הייתה agreement errors; missing את; ה in the wrong place in smichut.
- Number-gender polarity errors; mixed digit/word style.
- Calques (בסוף היום, לקחת תמונה); literary forms (אמי, imperative שב) in casual speech, or slang in respectful contexts.
- Niqqud inserted, or defective spelling mixed with full spelling.
- Punctuation shown on the wrong side, Latin words at line ends; broken prefixes across lines.
- Back-checker and specialist double-check: gender of every first-person present verb, viewer address form, religious expressions, swear-word intensity, political terms.

## 11. Default decisions for the language-specialist
- Speaker gender: from the pack; unknown -> rephrase (past tense, נראה לי, impersonal) and list it; last resort masculine with intent_flag.
- Viewers: אתם; one named person: their gender from the pack.
- Register: spoken Israeli Hebrew; של + pronoun; future-as-imperative; literary forms only for formal speech in the intent file.
- Names: glossary > Hebrew Wikipedia spelling > geresh transliteration.
- Profanity: same strength as the English; prefer Hebrew/English-loan swears over Arabic sexual curses unless intent is strongest; native_review: yes.
- Religious references: secular default; religious formulas only if the pack shows a religious speaker.
- Numbers: Netflix rule (1-10 words), digits allowed when the line exceeds limits.

## 12. Confidence and limits
- Verified: 42 chars, 2 lines, 17 CPS, ellipsis, no italics, Academy spelling, number rules (Netflix Hebrew guide). Durations from Netflix general rules.
- Low/medium confidence: YouTube code iw vs he in Studio and Korean UI label; ASCII vs Hebrew geresh/gershayim; slash inclusive forms for viewers; "עושה שכל" status; character-length estimate vs English; bidi behaviour of YouTube's SRT renderer.
- Native review recommended: section 5 slang and profanity, section 6 identity, religious and political terms, and gender-neutral strategies.
