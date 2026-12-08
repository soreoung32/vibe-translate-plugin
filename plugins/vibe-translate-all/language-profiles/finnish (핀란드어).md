---
language: Finnish
language_ko: 핀란드어
language_code: fi
profile_file: finnish (핀란드어).md
rank_tier: 4
created: 2026-11-09
sources:
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/215087558-Finnish-Timed-Text-Style-Guide (42 chars/line, 2 lines, 17 CPS adult; bottom-heavy; hyphen without space for 2nd speaker only; U+2026 ellipsis; hyphen at end when sentence continues; numbers 1-10 in words; "10 000"; "1,5"; "kello 7.45"; metric; acronyms without periods; generic "you" -> impersonal; no future tense; "so" not "niin"; mä/sä only in SDH; equal profanity severity; omit fillers; condensed style; refer to Kotus/VISK)
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements (min 5/6 s, max 7 s per event)
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/47550553159187-TTSG-Updates-December-2025 (Finnish limit raised to 42 characters per row)
  - https://trepo.tuni.fi/handle/10024/84173 (thesis: Finnish subtitles create an illusion of speech but underuse colloquial forms such as se for persons)
  - https://www.sktl.fi/@Bin/2522870/Ohjelmatekstityksen_laatusuositukset_web.pdf (SKTL Finnish subtitling quality recommendations; has a section "Puhekieli, slangi ja murteet"; body not readable, HTTP 403)
  - https://yle.fi/a/3-7109740 (Kotus name adviser: inflection of foreign names follows pronunciation)
  - https://journal.fi/virittaja/article/download/40429/9855/27937 (Virittäjä: apostrophe before the ending when a name is written with a final consonant but pronounced with a final vowel; historical source)
overall_confidence: medium
native_review_recommended: true
native_reviewed: false
---

# Finnish (핀란드어): English -> Finnish translation profile

## 1. Target variety and audience
- Standard Finnish (yleiskieli), spelling and inflection per Kotus (Kielitoimisto) and VISK, as the Netflix Finnish guide requires.
- Audience: Finland; Finnish speakers abroad. Viewers have high English proficiency, so English-flavoured syntax is noticed at once.
- **Written standard vs spoken Finnish (puhekieli).** Everyday speech differs strongly from the written norm: "mä/sä" for minä/sinä, "me mennään" for menemme, "se" for hän, dropped possessive suffixes ("mun koti" for kotini). Netflix allows mä/sä only in SDH, and Finnish translation subtitles normally keep written grammar (trepo thesis). Default for casual creator videos: **written-standard grammar with a casual voice**:
  - pronouns minä/sinä/hän, standard verb forms, possessive suffixes kept;
  - casualness through vocabulary, clitics and short sentences: "tosi", "ihan", "kiva", "siisti", "Mennään!" (hortative passive, which is standard);
  - no puhekieli spellings (mä, sä, mun, oon, tuu, mennään for "we go"), even when the context pack marks the speaker as very casual (confidence: medium; SKTL section not readable).

## 2. Register and address
- T/V: "sinä" (sinuttelu) vs "te" to one person (teitittely). Sinuttelu is the default almost everywhere, including toward bosses and teachers. Teitittely survives with the very old, in formal service and in ceremony.
- Viewers as a group: plural "te" ("Mitä te tykkäätte?"). Imperatives to the audience use plural forms ("Kertokaa kommenteissa!").
- Mapping context-pack cues: age hierarchy or honorific level -> still "sinä" plus polite forms (conditional "Voisitko…?", "kiitos", "ole hyvä"). Use "te" to one person only when the pack marks a formal or strongly deferential exchange with an elderly stranger (confidence: medium). Intimacy shows through clitics and nicknames, not pronouns. Do not add titles or surnames: Finns use first names. Finnish has no Mr/Mrs in speech ("herra/rouva" + surname is formal or ironic).

## 3. Pronouns, gender and number
- No grammatical gender. "Hän" = he/she, so gender is invisible. Risk: English sentences that need he vs she to track two people ("He told her he'd quit") become ambiguous ("Hän sanoi hänelle…"). Prevention: use names or nouns (poikaystävä, siskoni) from the context pack.
- Singular "they" and non-binary people -> "hän"; no special pronoun is needed.
- In standard text "hän" is for people and "se" for things and animals. "Se" for a person is puhekieli: avoid it.
- Gendered nouns are few: poikaystävä/tyttöystävä; neutral "kumppani", "kaveri", "ystävä". If sex is unknown and the noun reveals it, use the neutral noun and put it on the specialist's question list.
- Pro-drop: 1st and 2nd person subjects are omitted in written standard ("Olen väsynyt" = I'm tired); 3rd person subjects stay.
- Generic "you" -> zero person (Netflix): "If you practise, you get better" -> "Jos harjoittelee, kehittyy".

## 4. English -> Finnish contrasts (core)
1. **Object case and aspect.** Cause: English "I read the book" doesn't mark whether it was finished. Finnish must choose total object (accusative/genitive) vs partitive: "Luin kirjan" (finished it) vs "Luin kirjaa" (was reading it). Negation always takes partitive: "En nähnyt elokuvaa". Prevention: check the intent for completion; wrong case changes meaning.
2. **No future tense.** Use the present + a time word (Netflix): "I'll call you tomorrow" -> "Soitan huomenna". Intention -> "aion"; prediction -> "varmaan" + present. Never calque "tulen tekemään" for every "will".
3. **No articles.** Definiteness via word order and case: "Kirja on pöydällä" (The book is on the table) vs "Pöydällä on kirja" (There's a book on the table).
4. **"Have" is not a verb.** "I have a dog" -> "Minulla on koira" (adessive + olla). "Omistan" (I own) is a calque in casual talk.
5. **Yes/no questions and answers.** Questions use the clitic -ko/-kö, not intonation: "Tuletko?" Answers echo the verb: "Tulen." / "En tule." A bare "Kyllä" sounds stiff in casual speech.
6. **Clitics carry stance.** English "you know / right / I told you / too / either" -> -han/-hän ("Sanoinhan minä" = I told you, didn't I), -pa/-pä ("Onpa kiva!" = How nice!), -kin/-kaan (polarity: "Minäkin" = me too; "En minäkään" = me neither). -kaan/-kään only in negative clauses.
7. **Numerals take the partitive singular.** "Two cats" -> "kaksi kissaa" (not "kaksi kissat"); "50 euros" -> "50 euroa"; "5,000 won" -> "5 000 wonia".
8. **Inflecting foreign names and acronyms.** Endings follow pronunciation (Kotus via Yle) and vowel harmony. Korean names: "Minji" -> "Minjin" (gen.), "Minjille"; take the spelling from SOURCE_EN/glossary and never change it. Abbreviations take a colon: "BTS:n", "TV:ssä" (confidence: medium). A name written with a final consonant but pronounced with a final vowel takes an apostrophe: "Bordeaux'ssa". Brand compounds take a hyphen: "YouTube-kanava".
9. **Compounds are one word.** Writing them apart is an error and can change the meaning: "isoäiti" (grandmother) vs "iso äiti" (big mother).
10. **Uncle: maternal vs paternal.** "Uncle" -> "eno" (mother's brother) vs "setä" (father's brother; also a word for "any adult man"). Aunt "täti" and grandparents "isoäiti/mummo, isoisä/vaari" are neutral. Prevention: look in the context pack (the Korean kin term, e.g. 외삼촌 vs 삼촌/큰아버지). If unknown, ask the specialist.
11. **"So" and fillers.** Netflix: don't render "so" as "niin" unless an adjective or adverb follows ("so good" -> "niin hyvä"). Sentence-initial "so", "like", "well" -> drop or use "No," / "Eli".
12. **Lowercase.** Weekdays, months, nationalities, languages: "maanantaina", "marraskuussa", "korealainen", "puhun koreaa". Country names are capitalized: "Etelä-Korea"; Seoul -> "Soul" (established Finnish form; confidence: medium).
13. **False friends.** eventually -> "lopulta" (eventuaalinen = possible); actually -> "oikeastaan / itse asiassa"; sympathetic -> "myötätuntoinen" (sympaattinen = likeable); "nice" person -> "mukava", not "nätti" (pretty); "pretty good" -> "aika hyvä".
14. **Possessive suffixes.** "My home" -> "kotini" (or "minun kotini" for emphasis), not "minun koti".

## 5. Idiom, humor, slang, profanity
- Translate the function: "piece of cake" -> "helppo nakki"; "break a leg" -> "lykkyä tykö"; "not my thing" -> "ei minun juttuni". Puns only if the specialist offers a Finnish one; otherwise keep the point.
- Established loans in youth speech: "cringe", "random", "chillata", "vibat", "fiilis" (feeling), "okei", "sori". Inflect loan verbs as Finnish -ata verbs ("striimata" -> "striimasin") (confidence: medium per word).
- Profanity: match severity, never censor (Netflix). Mild: "hitto", "hemmetti", "voi ei". Mid: "paska" (shit), "helvetti" (hell), "saatana". Strong: "perkele", "vittu" ("fuck!"), "vitun" (intensifier "fucking"). "What the fuck" -> "mitä vittua"; "oh my god" -> "voi luoja" (mild) / "jumalauta" (strong). Mapping confidence: medium.

## 6. Sensitive terminology
- "Neekeri" is a slur; "musta" is the community-preferred term (confidence: medium). "Mustalainen" -> "romani"; "lappalainen" -> "saamelainen".
- Health and disability: "vammainen" is current; "kehitysvammainen" is accepted for intellectual disability; "mongoloidi" and "jälkeenjäänyt" are offensive.
- Identity: "homo", "lesbo" (self-labels; insults otherwise), "bi", "transihminen / transsukupuolinen", "muunsukupuolinen" (non-binary), "kaapista tuleminen" (coming out). Flag uncertain items to the specialist; never decide publication questions.

## 7. Typography and numbers
- Two speakers: hyphen without space on the second line only: "Mitä?" / "-Ei mitään." (Netflix).
- Sentence continuing into the next subtitle: end with " -" (Netflix: "Hän opetti minulle -"). Interruption or trailing off: "…" (U+2026). Continuation at start: "…säilyttäminen" (no space).
- Quotes: Finnish typographic norm ”…” (U+201D for both opening and closing), ’…’ inside (confidence: medium; Netflix examples show plain double quotes).
- Numbers: 1-10 in words, 11+ in digits, sentence-initial number in words. "10 000", "1,5", "klo 14.30" (24-hour clock, full stop). Dates "9.11.2026" or "9. marraskuuta"; ordinals take a full stop ("3. kerta"). Currency and percent after a space: "5 €", "50 %" (confidence: medium). Metric units.
- Acronyms without periods (USA, BBC). Range dash: en dash, "2–3".
- ä and ö are separate letters: never a/o or ae/oe.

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
    - one line if it fits in 42 characters
    - bottom-heavy (shorter top line), never only one or two words on the top line
    - break after punctuation or before conjunctions (ja, mutta, että, koska, kun, jos, joka)
    - never separate an attribute from its noun, a negative verb from its main verb (en / tiedä), a number from its unit, or a first name from a surname
    - never split a compound word across lines
    - one speaker per line; second speaker marked with a hyphen without space
  source: https://partnerhelp.netflixstudios.com/hc/en-us/articles/215087558-Finnish-Timed-Text-Style-Guide (durations: https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements)
  confidence: high
```
- Finnish words are long (cases, compounds); the Netflix guide asks for a condensed style. Expect more reduction than in English. There is no source for a length ratio, so none is given.

## 9. YouTube
- Expected YouTube Studio entry: "Finnish" (fi); Korean UI expected "핀란드어". Neither label was verified from a YouTube source (confidence: low). "fi" is the ISO 639-1 code and matches language-config. UTF-8 only (ä/ö break in legacy encodings).

## 10. Quality red flags
- Puhekieli leakage (mä, sä, mun, se for a person, "me mennään" for "we go").
- Calqued future ("tulen tekemään"), "omistan" for "have", articles rendered as "yksi"/"se".
- Wrong object case (total vs partitive), plural after numerals.
- Literal generic "you" as "sinä"; "niin" for every "so".
- Split compounds; missing colon or wrong vowel harmony in endings on foreign names and acronyms; capitalized weekdays or nationalities.
- Guessed eno/setä; "hän" ambiguity between two people; "te" to one viewer.
- The back-checker and the specialist must check aspect (object case), profanity severity, kin terms, and that no clause moved into another block.

## 11. Default decisions for the language-specialist
- Variety: written-standard grammar, casual vocabulary; no puhekieli spellings.
- Address: "te" (plural) to viewers; "sinä" to every individual, including elders; singular "te" only for a pack-marked formal exchange.
- Gender: "hän"; disambiguate with names when two people of the same person class collide.
- Uncle side unknown: set intent_flag; use the name if the line allows, otherwise "eno/setä" per the lowest-risk reading (confidence: low).
- Loanwords: keep if established in Finnish youth speech, otherwise use Finnish.
- Profanity: match severity; prefer "vittu/perkele" family over literal sexual terms.

## 12. Confidence and limits
- High (Netflix Finnish + general requirements): limits, CPS, durations, dual-speaker hyphen, continuation hyphen, ellipsis, number rules, time format, generic "you", future, "so".
- Medium: written-vs-spoken default (SKTL text unreadable; based on Netflix SDH rule and a thesis); singular "te" usage; colon/apostrophe inflection; "Soul"; quote glyph; "5 €"/"50 %"; profanity mapping; sensitive terms ("musta"); loan-verb forms.
- Low: eno/setä fallback; YouTube Studio labels (English and Korean UI); Finnish length relative to English.
- Native review recommended (tier 4): the puhekieli boundary for very casual creators, profanity scale, slang list, sensitive terms.
