---
language: Czech
language_ko: 체코어
language_code: cs
profile_file: czech (체코어).md
rank_tier: see multi-language-reference/language-config.md (variety: standard Czech)
created: 2026-11-08
sources:
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/115002884887-Czech-Timed-Text-Style-Guide (Netflix Czech guide: 42 chars, 2 lines, 17 CPS adult / 13 children, „ “ and ‚ ‘, U+2026 ellipsis, numbers 1-10 in words, decimal comma, space thousands separator, ordinals "13.", metric units, profanity not censored, -ová for real non-Czech female surnames, Czech transcription of non-Latin names, references IJP / SSJČ / ÚJČ dotazy)
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617 (Netflix general requirements: min 5/6 s, max 7 s per event)
  - https://prirucka.ujc.cas.cz/ (Internetová jazyková příručka, ÚJČ AV ČR; reference cited by Netflix)
  - https://digitalizace.rvp.cz/files/npi-typografie-digi-web.pdf (NPI typography: one-letter prepositions k s v z o u and conjunctions a i must not end a line; use non-breaking space)
  - https://ja.wordpress.org/plugins/zalomeni/ (Pravidla českého pravopisu: v, s, z, k not at line end; stricter typography extends to o, u, a, i)
  - https://en.wikipedia.org/wiki/Date_and_time_notation_in_the_Czech_Republic (dates "1. 12. 2009"; traditional time "3.15", colon now more common; ČSN 01 6910)
  - https://cs.wikipedia.org/wiki/Soul (Czech exonym "Soul" for Seoul)
  - https://cs.wikipedia.org/wiki/Pusan (Czech article title "Pusan"; official RR "Busan")
  - https://cs.wikipedia.org/wiki/Kim_Čong-un (Czech transcription of Korean personal names)
  - https://theses.cz/id/oaet4o/Stanjurova_Sabina_MDP_Archive.pdf (Czech transcription of Korean; young learners mostly use English-based romanization)
  - https://is.muni.cz/el/phil/podzim2014/CJA010/um/syntax-seminar_1.pdf (vykání as pragmatic substitution of 2nd plural)
  - https://romea.cz/en/czech-republic/alica-sigmund-herakova-responds-to-czech-daily-about-the-word-gypsy-yes-it-is-derogatory ("cikán" considered derogatory by Roma speakers)
  - https://ekonomickydenik.cz/simunkova-vydala-slovnik-novinare-treba-se-vyvarovat-slov-jako-vozickar-slepy-ci-hluchy/ (Ombudsman office media glossary: "člověk s postižením" instead of "postižený", "znakový jazyk" instead of "znaková řeč"; contested by some linguists)
overall_confidence: medium
native_review_recommended: true
native_reviewed: false
---

# Czech (체코어): English -> Czech translation profile

## 1. Target variety and audience
- Standard Czech (spisovná čeština), Latin script with diacritics á č ď é ě í ň ó ř š ť ú ů ý ž. One standard for Czechia and the diaspora; Slovak viewers also read Czech subtitles, but never mix Slovak forms in.
- Spoken Czech is diglossic: everyday speech uses obecná čeština ("dobrej" for "dobrý", "sem" for "jsem", "vokno" for "okno"). Subtitles use standard morphology and spelling; casualness comes from vocabulary, particles and word order, not from written colloquial endings (confidence: medium). Use obecná čeština endings only if the pack marks a deliberate characterization.
- Reference: Internetová jazyková příručka (IJP), as Netflix cites.

## 2. Register and address
- Two-way address that English "you" hides: tykání ("ty", 2nd singular) and vykání ("vy", 2nd plural used to one person).
- Vykání agreement trap: the auxiliary is plural but the participle and adjective stay singular and gendered: "Byl jste tam?" (to a man), "Byla jste unavená?" (to a woman); plural "Byli jste" means a group. AI often writes "Byli jste" to one person (confidence: medium on usage spread; standard per IJP-based grammar).
- Creator -> audience: plural "vy" with friendly imperatives ("Napište mi do komentářů", "Dejte vědět"), which reads as both plural and casual. "Vážení diváci" is TV-formal; avoid unless the pack shows formal address.
- Mapping cues from the pack: friends, siblings, partners, peers, adult to child, child to parents -> ty. Strangers, shop staff, teachers, bosses, clear upward hierarchy with deferential speech -> vykání. Respect toward parents goes into word choice, not vykání.
- Switching from vy to ty ("tykat si") is a marked event, normally offered by the older or higher-status person. Fix one form per pair in the decision log; switch only where the pack shows it.

## 3. Pronouns, gender and number
- Past tense (l-participle) and conditional mark gender for every person: "byl jsem / byla jsem" (I was), "udělal jsi / udělala jsi" (you did), "chtěla bych" (I'd like, f). English "I was so tired" forces speaker gender; "Did you see it?" forces addressee gender. Take both from the pack.
- Plural past tense: masculine animate "-li" vs feminine/inanimate "-ly" ("Kluci přišli" / "Holky přišly"), plus neuter "-la". Mixed or unknown group -> "-li". This is also a spelling trap (i/y).
- Pro-drop: "Šla jsem domů", not "Já jsem šla domů". Overt "já / ty" means contrast.
- Singular "they" / unknown gender: no established neutral pronoun; some nonbinary people use "oni" with plural agreement or neuter "ono" (confidence: low). Use only if the pack says so. Otherwise rephrase with present tense, nouns ("ten člověk") or impersonal forms ("Bylo mi smutno"). If impossible, masculine + specialist question list.

## 4. English -> Czech contrasts (core)
1. **Gendered past tense for I/you.** Ex.: "I cried all night" -> "Celou noc jsem brečela" (f) / "brečel" (m). Prevention: read speaker/addressee gender first; never default to masculine for a female creator.
2. **Clitic second position.** "jsem, jsi, se, si, mi, ti, ho, by" must sit in second position of the clause. Ex.: "Yesterday I saw him" -> "Včera jsem ho viděl" (not "Včera viděl jsem ho"); "I was afraid" -> "Bála jsem se". Prevention: check every clause with a clitic; English word order produces broken Czech.
3. **ty / vykání choice and vykání agreement.** Ex.: "Can you help me?" -> "Pomůžeš mi?" / "Pomůžete mi?"; "Were you there?" (to one woman, formal) -> "Byla jste tam?". Prevention: section 2; decision log.
4. **Aspect.** Ex.: "Did you read it?" -> "Četl jsi to?" (ever / process) vs "Přečetl jsi to?" (finished). Imperative: "Sedni si" (one-off), "Sedej!" (urging), negative imperative mostly imperfective: "Neboj se", "Nedělej to". Prevention: decide from intent.
5. **Particles carry English intonation.** "I told you!" -> "Vždyť jsem ti to říkala!"; "Come on!" -> "No tak!" / "Ale no tak!"; "Really?" -> "Fakt?"; "I guess" -> "asi / snad"; "So, ..." -> "Takže…". Prevention: use "vždyť, přece, no, teda, fakt, prostě, jako" for stress and fillers; at most one per line; "jako" as filler only in very casual speech.
6. **Vocative.** "Mom, look!" -> "Mami, koukej!"; "Peter" -> "Petře"; "darling" -> "miláčku"; "Mr Novák" -> "pane Nováku". Every Czech noun of address takes the vocative. Korean given names: vowel-final names stay unchanged ("Minji, pojď"); whether consonant-final Korean names take a vocative ending is unsettled (confidence: low), so leave them in nominative unless the Glossary decides.
7. **Female surnames and -ová.** Netflix: real non-Czech female surnames take -ová ("Angela Merkelová"). Korean women's surnames are usually left without -ová in practice ("Kim", "Pak") (confidence: low). Male foreign surnames decline: "s panem Kimem". Prevention: Glossary first; flag every Korean female surname.
8. **Korean names and places.** Czech exonyms: "Soul" (not "Seoul"), "Pusan" (cs.wikipedia title; "Busan" also seen). Politics/news use Czech transcription ("Kim Čong-un"); K-pop and fandom contexts use Revised Romanization ("Jimin", "Jeju"). Order: Glossary > established Czech exonym > RR for people (surname first). Netflix: transcribe non-Latin names in Czech transcription; for creator content follow Glossary (confidence: medium).
9. **No articles.** "A guy came up to me" -> "Přišel ke mně nějaký kluk"; "the guy from before" -> "ten kluk". Prevention: new info goes to the end of the sentence; never "jeden" for "a" unless counting.
10. **Numeral agreement.** "1 rok / 2-4 roky / 5+ let"; "a million views" -> "milion zhlédnutí"; "5 friends" -> "5 kamarádů". Compound 22-24: "22 let" and "dvacet dva roky" both occur (confidence: medium). Prevention: check every number + noun.
11. **Negation written on the verb, double negation.** "I don't know" -> "Nevím"; "I never told anyone anything" -> "Nikdy jsem nikomu nic neřekla". Object stays accusative ("Nemám čas"); genitive of negation is archaic in Czech (unlike Polish). Prevention: every "ni-" word needs "ne-" on the verb, written together.
12. **svůj vs jeho/její.** "She lost her phone" -> "Ztratila svůj telefon" (own) vs "její telefon" (another woman's); body parts without possessive: "Umyla jsem si vlasy". Prevention: "svůj" when owner = subject; dative "si/mi" for body parts.
13. **False friends.** "actually" -> "vlastně / ve skutečnosti" (not "aktuálně" = currently); "eventually" -> "nakonec" (not "eventuálně" = possibly); "sympathetic" -> "soucitný" (not "sympatický" = likeable); "ordinary" -> "obyčejný" (not "ordinérní" = vulgar); "pathetic" -> "ubohý" (not "patetický" = grandiloquent); "preservative" -> "konzervant" (not "prezervativ" = condom); "chef" -> "kuchař" (not "šéf" = boss); "control" -> "ovládat" (not "kontrolovat" = check).
14. **Calques.** "That's crazy" -> "To je síla / Šílený / Masakr" (not "To je bláznivé"); "I'm so excited!" -> "Strašně se těším!"; "It is what it is" -> "Holt to tak je"; "Have a nice day" -> "Hezký den". Prevention: translate the function.
15. **Culture-specific references.** Currency declines: "10 000 wonů"; no conversion. Korean address words ("oppa", "unni") only if the pack marks fandom context; else the relationship ("brácha", "ségra") or drop.

## 5. Idiom, humor, slang, profanity
- Translate the effect: "piece of cake" -> "hračka"; "I'm dead" (laughing) -> "Já nemůžu" / "Umírám"; "No way!" -> "To snad ne!" / "Neblázni!".
- Profanity (Netflix: never censor; match severity). Scale (confidence: medium): mild "sakra, kruci, do háje, hergot" < medium "do prdele, hovno, prdel" < strong "kurva, do píči, zmrd, vyser se na to". "Kurva" as a spoken filler is frequent but strong in writing. Default: "damn" -> "sakra"; "shit!" -> "do prdele!" / "hovno" (literal); "fuck!" -> "kurva!" only at top intensity in the pack.
- Stay or accepted loanwords: "okej", "fajn", "lajk", "vlog", "stream", "story" (Instagram), "youtuber"; Czech verbs from English ("lajkovat", "streamovat") are fine in casual speech.

## 6. Sensitive terminology (flag only; never decide publication)
- Roma: "Rom / Romka / Romové"; "cikán" is considered derogatory by many Roma (romea.cz) though still in dictionaries.
- Race: "negr" is a slur; "černoch" is the traditional neutral term but contested by some (confidence: low); "člověk tmavé pleti" as cautious alternative.
- Disability: "člověk s postižením" (ombudsman glossary), "znakový jazyk", "vozíčkář" (self-used by some; the glossary discourages it) (confidence: medium).
- LGBT+: "gay" (also "gej"), "lesba" (common, can sound crude) vs "lesbička" (softer), "bisexuál/ka", "trans osoba", "nebinární". "Homosexuál" clinical; "buzerant", "buzna", "teplouš" slurs unless reclaimed in the source.
- Politics: "na Ukrajině" is standard; "v Ukrajině" appears since 2022 as a statehood marker (confidence: low). Mirror the English stance on abortion and similar topics.

## 7. Typography and numbers (Netflix Czech guide unless noted)
- Quotation marks „ “ (U+201E + U+201C, low-high), no inner spaces; nested ‚ ‘. Song titles in quotes; book/film titles in italics (plain SRT: use „ “).
- Two speakers in one block: each line starts with "- "; max one speaker per line. Mid-sentence dash: spaced en dash " – " (Czech typography; confidence: medium).
- Ellipsis "…" (U+2026), not at a split between continuous subtitles.
- Numbers: one to ten in words, above ten numerals; sentence-initial numbers in words. Decimal comma "23,99"; thousands with a space "10 000"; leading zero "0,5"; ordinals with period "13.".
- Percent: "5 %" (space) as noun, "5%" as adjective ("5% sleva") (IJP rule; confidence: medium). Currency after a space: "100 Kč", "5 $".
- Dates: "8. 11. 2026" (spaces) or "8. listopadu 2026". Time: 24-hour, "14.30" traditional, "14:30" now more common; pick one per file.
- Capitalization: lowercase months, weekdays, nationality adjectives ("korejský"); capital inhabitant nouns ("Korejec, Korejka"). Acronyms without periods (BBC, USA). Metric units.
- Line ends: never end a line with v, s, z, k; stricter norm also o, u, a, i. Move them to the next line.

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
    - bottom-heavy; never leave only one or two words on the top line
    - never end a line with a one-letter word (v, s, z, k, o, u, a, i)
    - break after punctuation or before conjunctions and prepositions
    - keep clitics (jsem, se, si, mi, ho) on the line of their clause
    - do not split noun + adjective, number + unit, first name + surname
    - each speaker on its own line starting with "- "
  source: https://partnerhelp.netflixstudios.com/hc/en-us/articles/115002884887-Czech-Timed-Text-Style-Guide
  confidence: high
```
- 42 / 2 / 17 from the Netflix Czech guide (fetched 2026-11-08); durations from Netflix general requirements. count_spaces follows project convention (medium). One-letter-word rule from Czech typography sources.

## 9. YouTube
- Language "Czech", code "cs" (matches language-config.md). Korean UI label expected "체코어"; not verified inside YouTube Studio this session. No regional variants. Encoding UTF-8 (ě, ř, ů break under Windows-1250 / ISO-8859-2 mismatches).

## 10. Quality red flags
- Masculine past tense for a female speaker/addressee; "-li/-ly" mismatch or i/y misspelling.
- Misplaced clitics ("Včera viděl jsem"); "Byli jste" to one person in vykání.
- Written obecná čeština endings without a pack reason, or stiff bookish register for casual speech.
- Overt "já/ty" everywhere; "jeden" for "a"; possessive on body parts; "jeho" where "svůj" is needed.
- False friends from item 13; "Seoul" instead of "Soul"; Polish/Slovak forms creeping in.
- English quotes or Polish ” closing mark; ASCII "..."; decimal point; one-letter word at line end.
- Profanity level shifted ("kurva" for mild "damn", or "sakra" for strong "fuck").
- Back-checker and specialist must check: speaker/addressee gender, plural agreement, address form, clitic order, aspect, profanity level.

## 11. Default decisions for the language-specialist
- Audience: plural "vy". Peers, family, partners, children: "ty". Strangers, service roles, upward hierarchy: vykání with singular gendered participle.
- Unknown gender: rephrase; if impossible, masculine + flag (intent_flag if intent-relevant). Mixed/unknown group: "-li".
- Register: standard morphology + colloquial vocabulary and particles.
- Names: Glossary > Czech exonym (Soul, Pusan) > RR for people; Korean female surnames without -ová unless Glossary says otherwise.
- Profanity: same force; "kurva"-level only at top intensity.
- Sensitive terms: community-preferred form from section 6, flagged.

## 12. Confidence and limits
- Subtitle limits: high (Netflix Czech guide). count_spaces: medium (project convention).
- Low / medium, native review recommended: written obecná čeština policy; vocative of Korean names; -ová for Korean female surnames; "Pusan" vs "Busan" preference; neutral pronouns ("oni"/"ono"); "černoch" status; "v/na Ukrajině"; profanity middle tier; percent spacing rule; en dash convention; compound numeral agreement (22 let / 22 roky).
- IJP pages could not be opened directly (vykání agreement and percent rule from grammar knowledge and secondary sources).
- YouTube Studio labels ("Czech" / "체코어") not verified inside Studio.
