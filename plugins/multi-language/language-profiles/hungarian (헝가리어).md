---
language: Hungarian
language_ko: 헝가리어
language_code: hu
profile_file: hungarian (헝가리어).md
rank_tier: 3
created: 2026-11-08
sources:
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/115003064248-Hungarian-Timed-Text-Style-Guide (Netflix Hungarian guide: 42 chars, 2 lines, 17 CPS adult / 13 children, „ ” and » «, U+2026, numbers 1-10 in words, decimal comma, space thousands separator for 5+ digits, time 10.00 or 10:00, currency written out, profanity, Korean names, reference AkH 12 / helyesiras.mta.hu)
  - https://backlothelp.netflix.com/hc/en-us/articles/215758617 (Netflix general requirements: min 5/6 s, max 7 s per event)
  - https://helyesiras.mta.hu/helyesiras/default/akh12 (AkH 12th edition: §82 f) hyphenated suffixes "DNS-sel", "4-gyel", "15%-kal"; §113 "EU-csatlakozás"; §147 addressee pronouns lowercase, capital allowed for respect)
  - https://real.mtak.hu/242437/ (Blahó 2026: Hungarian transcription of Korean names based on Mártonfi, exceptions Szöul, Phenjan; press uses "taekwondo")
  - https://real-eod.mtak.hu/20012/ (Keleti nevek magyar helyesírása, 1981)
  - https://real.mtak.hu/219240/1/ISSN_1788-9979_vol_14_no_2_2019_073-088.pdf (Hungarian T/V: tegezés vs magázás / önözés / tetszikelés)
  - https://real.mtak.hu/228782/ (Domonkosi 2024, A megszólítás gyakorlatai, address practices)
  - https://www.hrw.org/news/2026/04/22/hungary-top-eu-court-rules-anti-lgbt-law-unlawful (CJEU C-769/22 ruling on the 2021 "child protection" law)
  - https://www.euronews.com/2026/04/21/eu-court-rules-orbans-anti-lgtbq-law-breaches-core-values-calls-on-budapest-to-cancel-it
overall_confidence: medium
native_review_recommended: true
native_reviewed: false
---

# Hungarian (헝가리어): English -> Hungarian translation profile

## 1. Target variety and audience
- Standard Hungarian (köznyelv), Latin script with long vowels and double acute: á é í ó ö ő ú ü ű. Orthography follows AkH 12 (2015) / helyesiras.mta.hu, as the Netflix guide prescribes.
- One standard serves Hungary and the Hungarian minorities in Slovakia, Romania (Transylvania), Serbia (Vojvodina) and Ukraine; avoid regional words and Budapest-only youth slang.
- Never replace ő/ű with õ/û (Latin-1 lookalikes) or ô/û.

## 2. Register and address
- English "you" hides a choice between **te** (singular informal), **ti** (plural informal), **ön / maga** (formal, verb in 3rd person: "Tudja, hol van?" = "Do you know where it is?"), plural **önök / maguk**, and **tetszik + infinitive** ("Hogy tetszik lenni?" = "How are you?", to elderly people from children/young adults). Source: real.mtak.hu/219240.
- "maga" can sound cold, condescending or quarrelsome; "ön" is neutral-official (shops, institutions, media). Default formal form: "ön", pronoun usually dropped (the 3rd-person verb carries it) (confidence: medium).
- Creator -> audience: plural informal **ti** ("Sziasztok!", "Írjátok meg kommentben!", "Iratkozzatok fel!"). "Önök" sounds like a TV announcement.
- Mapping context-pack cues: friends, siblings, partners, peers, parents and children -> te. Adult to older stranger, staff, boss/teacher with deferential speech in the pack -> ön (3rd-person verb). Young speaker to a clearly elderly person -> tetszik-construction + "néni / bácsi" ("Kim néni"). Modern workplaces often use te among colleagues; use te unless the pack shows deferential speech (confidence: low).
- Switching te <-> ön ("Tegeződjünk!") is a marked event; fix one form per pair, log it, switch only where the pack shows the relationship changing.
- Pronouns in dialogue lowercase ("te", "ön"); capital "Ön" belongs to letters (AkH §147 allows it for respect).

## 3. Pronouns, gender and number
- No grammatical gender. "ő" = he/she/singular they; verbs and adjectives never mark gender. English singular "they" -> "ő" with no change.
- The loss runs the other way: English uses "he ... she" to keep two people apart ("He told her he was leaving"). "Mondta neki, hogy elmegy" is ambiguous. Use names, "a srác / a lány", or "az illető" where confusion is possible.
- Gender appears only in nouns: "barát" (friend) vs "barátnő" (female friend OR girlfriend); "a barátom" can also read "my boyfriend". Choose from the relationship in the pack; if unknown use "egy ismerősöm" / "egy haverom" and flag.
- Pro-drop for subject AND object: "Láttam" (I saw [him/her/it]). Overt "én/te" = contrast or focus.
- Nouns after numerals and quantifiers stay singular: "három barát" (three friends), "sok ember" (many people), never "három barátok".

## 4. English -> Hungarian contrasts (core)
1. **Definite vs indefinite conjugation.** The verb changes with object definiteness: "Látok egy kutyát" (I see a dog) vs "Látom a kutyát" (I see the dog); "I love you" -> "Szeretlek" (-lak/-lek = I -> you). "I know" -> "Tudom" (I know it), not "Tudok" (I can / I know something). Prevention: check every transitive verb against its object; never add "azt" just to copy English "it".
2. **T/V choice per pair.** "Can you help me?" -> "Segítesz?" (te) / "Segítetek?" (ti) / "Tudna segíteni?" (ön, conditional 3rd person). Prevention: section 2 mapping; decision log.
3. **Age-marked sibling words.** English "brother/sister" hide relative age; Hungarian must choose "báty" (older brother) / "öcs" (younger brother) / "nővér" (older sister) / "húg" (younger sister). The Korean original almost always encodes this; take it from the relationship cues in the context pack. "nővér" also means "nurse". Use "testvér" only if age is unknown.
4. **Focus position and verbal prefixes.** The stressed element stands directly before the verb and pushes the prefix after it: "Megcsináltam" (I did it, done) vs "Én csináltam meg" (I was the one who did it) vs "Nem csináltam meg" (I didn't do it). English stress ("I did NOT say that") -> "Ezt nem mondtam." Prevention: decide focus from the intent; never copy English SVO order.
5. **Aspect via prefixes; no perfect tense.** "Ettem" (I ate some / was eating) vs "Megettem" (I ate it up); "I've lived here for three years" -> "Három éve itt lakom" (present); "I'm going to do it" -> "Megcsinálom" (present + prefix = future). Prevention: no "fogok" chains for every future; keep "fog" for emphasis.
6. **Articles: a/az and overused "egy".** "az" before a vowel sound, judged by pronunciation for acronyms ("az ENSZ", "a BTS"). English "a" is often dropped: "He's a teacher" -> "Tanár." (not "Ő egy tanár", a known anglicism). Prevention: drop "egy" with predicate nouns and generic nouns.
7. **Suffixes on foreign names, acronyms, numbers (vowel harmony by pronunciation).** "with BTS" -> "a BTS-szel" (AkH §82 f "DNS-sel"); "in 2026" -> "2026-ban"; "by 15%" -> "15%-kal"; "in Seoul" -> "Szöulban"; "with Jimin" -> "Jiminnel". Prevention: hyphen after acronyms, digits and %; check -val/-vel assimilation (doubled consonant) and harmony by pronunciation.
8. **Korean names and places.** Netflix: use the English (Revised Romanization) form of Korean names, not the academic Hungarian transcription (Mártonfi system, 1981). Established exonyms stay: "Szöul", "Phenjan" (real.mtak.hu/242437). "Busan" vs "Puszan" both appear (confidence: low). Korean surname-first order matches Hungarian name order ("Kim Minji"); never reverse it.
9. **Long-scale numbers.** "billion" -> "milliárd" (NOT "billió", which is 10^12); "trillion" -> "billió". "a million views" -> "egymillió megtekintés" (singular noun). Prevention: check every large number.
10. **Double negation.** "I never told anyone anything" -> "Soha senkinek nem mondtam semmit"; "Nobody came" -> "Senki nem jött". Prevention: every "se-/soha" word keeps "nem/sem" on the verb.
11. **Possession by suffix; no "have" verb.** "my mom" -> "anyám / anyukám / anyu"; "I washed my hair" -> "Megmostam a hajam"; "I have a sister" -> "Van egy húgom/nővérem" (possessive + "van"). Overt "az én ..." = contrast only.
12. **False friends.** "eventually" -> "végül" (not "eventuálisan" = possibly); "actually" -> "igazából, valójában" (not "aktuálisan" = currently); "sympathetic" -> "együttérző" (not "szimpatikus" = likeable); "control" -> "irányítás" ("kontroll" = checking); "novel" -> "regény" ("novella" = short story); "pathetic" -> "szánalmas" (not "patetikus" = grandiloquent); "excited" -> "izgatott" can read as nervous; prefer "Nagyon várom!" for anticipation.
13. **Calques.** "That makes sense" -> "Logikus / Értem" ("Ennek van értelme" is an anglicism); "Oh my God" -> "Úristen!"; "It is what it is" -> "Ez van."; "Have a good one" -> "Szép napot!". Translate the function, not the words.
14. **Culture-specific references.** Currency written out (Netflix): "10 000 won", declined "10 000 wonért"; no conversion. Korean address words ("oppa", "unnie") only if the pack marks a fandom context; otherwise "bátyám / nővérem" or the name.

## 5. Idiom, humor, slang, profanity
- Translate the effect: "piece of cake" -> "gyerekjáték"; "I'm dead" (laughing) -> "Meghalok / Ez nagyon durva"; "No way!" -> "Ne már! / Na ne!"; "ciki" for embarrassing (young viewers also use "cringe").
- Netflix: never censor; match severity. Scale (confidence: medium): mild "a francba, basszus, a fenébe" < medium "a picsába, szar, rohadt" < strong "baszd meg / bazdmeg, kurva (as intensifier), faszom, geci". "kurva jó" is common in speech but strong in writing. Default: "damn" -> "a francba"; "shit!" -> "a picsába" (or "basszus" for mild use); "fuck!" -> "baszd meg" only at top intensity in the pack.
- Netflix: do not translate interjections understood as-is ("ew", "shh"); translate "wow" and "hey" where Hungarian "hé" would mean something else.
- Established loanwords: "oké", "videó", "vlog", "lájk(ol)", "komment(el)", "feliratkozás", "streamel"; brand and group names in Latin script with hyphenated suffixes where needed.

## 6. Sensitive terminology (flag only; never decide publication)
- Roma: "roma" is the neutral/official term; "cigány" is a self-designation for many but often pejorative from outsiders. Default "roma" and flag (confidence: medium).
- Race: "néger" is offensive; use "fekete (bőrű)".
- LGBTQ+: "meleg" (gay), "leszbikus", "biszexuális", "transznemű", "nembináris"; "homoszexuális" sounds clinical; "buzi" is a slur. Hungary's 2021 "child protection" law restricting LGBTQ content for minors was ruled contrary to EU law by the CJEU (C-769/22, 21 April 2026); the topic remains politically and legally loaded. Flag LGBTQ-themed videos to the main agent; never decide publication.
- Migration: "migráns" / "menekült" / "bevándorló" carry political stance since 2015; mirror the English (migrant -> migráns, refugee -> menekült, immigrant -> bevándorló).
- Disability: "fogyatékossággal élő" preferred over "fogyatékos" as a noun; "nyomorék" is a slur (confidence: medium).

## 7. Typography and numbers
- Quotes: „ ” without inner spaces; nested » « (Netflix). Ellipsis "…" (U+2026); none when a sentence continues into the next subtitle.
- Two speakers: "- " at the start of each line (Netflix: dash followed by a space). Mid-sentence dash (gondolatjel): spaced en dash " – " (confidence: medium).
- Numbers: 1-10 in words ("kettő", "három"), numerals above; sentence-initial numbers in words (not dates). Decimal comma "1,5"; space before the last three digits for 5+ digits ("10 000"; "1000" unspaced). Percent attached: "15%" (AkH "15%-kal").
- Ordinals: digit + period ("8." = 8th; "a 3. rész" = part 3). Dates: "2026. november 8.", numeric "2026. 11. 08." (year-month-day; confidence: medium). Time "10.00" or "10:00", one style per file (Netflix).
- Currency written out, no symbols ("dollár", "euró", "forint", "won").
- Lowercase months, weekdays, nationalities, languages ("november", "hétfő", "koreai"). Abbreviations take a period ("dr.", "ált."); units and acronyms do not ("kg", "ENSZ").
- Hyphenated suffix forms ("BTS-szel", "2026-ban") must never break at the hyphen.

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
    - bottom-heavy pyramid when two lines
    - do not end a line with an article (a, az, egy) or with "nem"/"ne" cut off from its verb
    - never break inside a hyphenated suffix form (BTS-szel, 2026-ban, 15%-kal)
    - do not split number + unit, surname + given name, adjective + noun
    - each speaker on its own line starting with "- "
  source: https://partnerhelp.netflixstudios.com/hc/en-us/articles/115003064248-Hungarian-Timed-Text-Style-Guide
  confidence: high
```
- 42 / 2 / 17 from the Netflix Hungarian guide (fetched 2026-11-08). Durations from Netflix general requirements. count_spaces follows project convention (medium). Line-end rules for articles and "nem" are typographic practice, not Netflix (confidence: low).
- Hungarian words run long (agglutination, e.g. "megkérdezhettem volna" = "I could have asked"), so CPS pressure is frequent. Shorten by dropping pronouns and "egy", not meaning.

## 9. YouTube
- Language "Hungarian", code "hu" (language-config.md). Korean UI label expected "헝가리어", Hungarian UI "magyar"; not verified inside YouTube Studio in this session. No regional variants. Encoding UTF-8 (ő and ű do not exist in Latin-1; Windows-1250 mismatches corrupt them).

## 10. Quality red flags
- Definite/indefinite conjugation mismatch ("Tudok" for "I know it"; "Látok a kutyát").
- "billió" for billion; plural noun after numerals ("két barátok").
- te/ön drift within a pair; "önök" to a YouTube audience; "maga" where the pack shows politeness.
- "Ő egy ..." anglicisms; mechanical "én/te/azt"; English word order hiding focus.
- "testvér" or the wrong age-sibling word when the pack gives age; "barátnő" misread as girlfriend.
- Missing hyphen or wrong harmony on suffixed names/acronyms; "Seoul" instead of "Szöul".
- õ/û instead of ő/ű; English quotes; ASCII "..."; currency symbols; decimal point.
- False friends of item 12; profanity off by a level.
- Back-checker and specialist must check: conjugation type, address form, sibling age, focus/negation position, large numbers.

## 11. Default decisions for the language-specialist
- Audience: ti. Peers, family, partners: te. Strangers, staff, upward hierarchy: ön (pronoun dropped). Elderly stranger addressed by a young speaker: tetszik + néni/bácsi.
- Gender: nothing to resolve for "ő"; for "friend/partner" of unknown sex use "barátom / párom" ("párom" = my partner, gender-neutral) and flag if romance is ambiguous.
- Sibling age unknown in the pack: "testvér" and put it on the question list.
- Names: Glossary > Hungarian exonym (Szöul, Phenjan) > Revised Romanization; surname first.
- Profanity: same force; top-level words only at top intensity in the pack.
- Sensitive terms: section 6 neutral forms, flagged.

## 12. Confidence and limits
- Subtitle limits: high (Netflix Hungarian guide). count_spaces: medium (project convention).
- Native review recommended (low/medium): ön vs maga default; te in workplaces; profanity scale mapping; "roma/cigány" default; disability wording; "Busan/Puszan"; line-end rules for articles and "nem"; numeric date form; en dash convention.
- YouTube Studio labels ("Hungarian" / "헝가리어") not verified inside Studio.
- The AkH 12 online text was read only partially (§82 f, §113, §147); §217 (silent final letters in foreign names, e.g. names ending in mute -e) was not read.
