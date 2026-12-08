---
language: Serbian
language_ko: 세르비아어
language_code: sr
profile_file: serbian (세르비아어).md
rank_tier: 4 (see multi-language-reference/language-config.md; variety: Latin script, ekavian standard)
created: 2026-11-09
sources:
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/115002813348-Serbian-Timed-Text-Style-Guide (Netflix Serbian guide: Latin and Cyrillic deliverables, 42 chars, 2 lines, 17 CPS adult / 13 children, „ “ and ’ ’, U+2026, hyphen without space for 2nd speaker, numbers 1-10 in words, decimal comma, space separator from 5 digits, dates 20.2.2004, year followed by period, currency after amount, never censor, equivalent profanity severity)
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617 (Netflix general requirements: min 5/6 s, max 7 s per event)
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/115002790368-Croatian-Timed-Text-Style-Guide (separate Croatian standard; used only to show Serbian/Croatian are delivered separately)
  - https://sr.wikipedia.org/sr-el/Kim_Džong_Un (Serbian Latin transcription of Korean: "Kim Džong Un", "Seul", "Pjongjang"; surname first)
  - https://hrcak.srce.hr/file/10821 (Serbian orthography accepts phonetic spelling of foreign names, unlike Croatian)
  - https://asistent.ceon.rs/index.php/comman/article/view/43242 (Serbian press often errs by copying source-language spelling of foreign names; Pravopis srpskoga jezika as norm)
  - https://rferl.org/a/in-the-age-of-the-internet-serbia-aims-to-keep-its-cyrillic-alive/29458055.html (Cyrillic constitutional script; Latin dominates online)
  - https://emerging-europe.com/?p=53717 (.rs Latin vs Cyrillic domain registrations; Latin preference)
  - https://bemultilingual.ca/blog/languages-youtube (third-party list of YouTube languages: "Serbian", "Serbian (Cyrillic)", "Serbian (Latin)")
  - https://www.searchapi.io/docs/parameters/youtube-transcripts/lang (YouTube transcript language code "sr" = Serbian)
overall_confidence: medium
native_review_recommended: true
native_reviewed: false
---

# Serbian (세르비아어): English -> Serbian translation profile

## 1. Target variety and audience
- Standard Serbian as used in Serbia: **ekavian** reflex ("mleko, lepo, dete, video, reka"), **Latin script** (latinica) with č ć đ dž š ž lj nj. Latin dominates online and on YouTube; Cyrillic is the constitutional script (RFE/RL).
- Cyrillic option: Netflix delivers Serbian in both scripts. Whether to add a Cyrillic file is a creator decision (language-config.md); conversion Latin -> Cyrillic is mechanical except lj/nj/dž (one Cyrillic letter each: љ њ џ) and foreign words. Not covered further here.
- Ijekavian ("mlijeko, dijete, vidio") is standard for Serbs in Bosnia and Montenegro; do not use it for this file. Viewers in Croatia, Bosnia and Montenegro understand the text, but never mix in Croatian forms (item 4.4).

## 2. Register and address
- English "you" hides **ti** (singular informal) vs **Vi/vi** (plural, and polite singular).
- Polite Vi agreement: verbs and l-participles go plural masculine even to one woman: "Jeste li bili tamo?" (Were you there?), "Vi ste umorni?" (confidence: medium; adjective-singular "Vi ste umorna" also heard colloquially). Capital "Vi" is a letter convention; in dialogue subtitles use lowercase "vi" (confidence: low).
- Creator -> audience: plural "vi" with friendly imperatives: "Pišite mi u komentarima", "Javite mi", "Lajkujte i zapratite". Formal "Poštovani gledaoci" sounds like TV news.
- Mapping cues from the context pack: friends, siblings, partners, peers, adult to child, children to parents -> ti. Strangers, staff, teachers, bosses, elders shown with clear deference -> Vi. Serbian adults switch to "ti" fast among peers; fix one form per pair in the decision log and switch only where the pack shows it ("Možemo na ti" = let's use ti).

## 3. Pronouns, gender and number
- Past tense = "biti" + gendered l-participle: "bio sam / bila sam" (I was), "rekao si / rekla si" (you said); predicate adjectives too: "umorna sam" (I'm tired, f). English "I was so scared" forces speaker gender; "Did you like it?" forces addressee gender. Take both from the pack.
- Plural participles: "-li" (m or mixed), "-le" (f only), "-la" (neuter). Mixed/unknown group -> "-li".
- Pro-drop: "Bila sam kod kuće", not "Ja sam bila...". Overt "ja/ti" = contrast.
- Singular "they" / unknown gender: no established neutral pronoun. Rephrase with present tense, nouns ("ta osoba") or impersonal forms ("Bilo mi je teško"). If impossible, masculine + specialist question list.
- Feminine job nouns ("profesorka, doktorka, psihološkinja") are promoted by gender-equality legislation but some forms are debated (confidence: low). Use common ones for women; flag rare coinages.

## 4. English -> Serbian contrasts (core)
1. **Gendered past tense and adjectives.** "I cried all night" -> "Plakala sam celu noć" (f) / "Plakao sam" (m). Prevention: check speaker/addressee gender before every past tense; never default masculine for a female creator.
2. **Clitic second position and cluster order.** Clitics (sam, si, je, se, mi, ti, ga, joj, li, ću) sit after the first stressed word, in the order li - aux - dative - accusative - se - je: "Juče sam ga video" (I saw him yesterday), "Dao mu ga je" (He gave it to him), "Bojala sam se" (I was scared). Prevention: check every clause; English order gives "Juče video sam ga".
3. **ti / Vi choice.** "Can you help me?" -> "Možeš li da mi pomogneš?" / "Možete li da mi pomognete?" Prevention: section 2; decision log.
4. **Croatian leakage (high risk for AI).** Serbian: "hiljada" (not "tisuća"), "hleb" (not "kruh"), "nedelja" (week; not "tjedan"), "voz" (not "vlak"), "fudbal" (not "nogomet"), "januar, februar" (not "siječanj"), "šta" (not "što" for "what"), "uopšte" (not "uopće"), and ekavian "lepo, dete" (not "lijepo, dijete"). Serbian prefers "da" + present: "Hoću da idem" (I want to go) over "Hoću ići". Prevention: scan every file for these.
5. **Aspect.** "Did you read it?" -> "Jesi li čitao?" (process/ever) vs "Jesi li pročitao?" (finished); "Don't do that" -> "Nemoj to da radiš" (imperfective). Decide from intent.
6. **Particles carry English intonation.** "Come on!" -> "Ajde!" / "Ma daj!"; "I told you!" -> "Pa rekla sam ti!"; "Really?" -> "Stvarno?" / "Ozbiljno?"; "I guess" -> "valjda"; "so, ..." -> "Dakle…" / "E, pa…"; "bro" -> "brate". "Bre" is strongly Serbian and casual; max one particle per line.
7. **Vocative.** Address forms take vocative: "Brate", "druže" (from drug), "Gospodine Petroviću" (Mr Petrović), "dušo" (darling), "mama/mamo". Korean names ending in a vowel stay unchanged ("Minji, dođi"); consonant-final Korean male names may take "-e" ("Džune") (confidence: low) -> keep nominative unless the Glossary decides.
8. **Declining foreign names.** Masculine consonant-final names decline: "sa Kimom", "kod Parka"; feminine consonant-final names do not ("sa Sujin"). Never use a hyphen before the ending ("Kima", not "Kim-a").
9. **Foreign names and Korean transcription.** Serbian orthography writes foreign names phonetically even in Latin: "Džordž", "Šekspir", "Seul", "Pjongjang", "Kim Džong Un" (Korean j -> dž, ch -> č, eo -> o; surname first). Netflix instead keeps original spelling in Latin; YouTube fandom often keeps idol names in English romanization ("Jimin") (confidence: low). Order: Glossary > established Serbian form for places (Seul, Pjongjang) > for people, the form in the Glossary or terminology table; flag otherwise. Busan: "Busan" vs "Pusan" unverified (confidence: low).
10. **No articles.** "A guy came up to me" -> "Prišao mi je neki lik"; "the guy from before" -> "onaj lik od malopre". Never "jedan" for "a" unless counting.
11. **Numeral agreement.** 1 -> nom. sg ("1 godina"), 2-4 -> paucal ("2 godine", "tri prijatelja"), 5+ -> gen. pl. ("5 godina", "pet prijatelja"); last digit rules: "21 godina", "22 godine". Check every number + noun.
12. **Negation.** "I never told anyone anything" -> "Nikad nikome ništa nisam rekla" (double negation required). "ne" is written apart from verbs ("ne znam", not "neznam") except "neću, nemam, nisam, nemoj".
13. **svoj vs njen/njegov.** "She lost her phone" -> "Izgubila je svoj telefon"; "njen telefon" = another woman's. Body parts: "Oprala sam kosu" (no possessive).
14. **False friends.** "actually" -> "zapravo / u stvari" (not "aktuelno" = current); "eventually" -> "na kraju" ("eventualno" = possibly); "sympathetic" -> "saosećajan" ("simpatičan" = likeable); "pathetic" -> "jadan" ("patetičan" = melodramatic); "preservative" -> "konzervans" ("prezervativ" = condom); "chef" -> "kuvar" ("šef" = boss); "fabric" -> "tkanina" ("fabrika" = factory); "magazine" -> "časopis" ("magacin" = warehouse).
15. **Calques.** "That's crazy" -> "Ludilo!"; "I'm so excited!" -> "Jedva čekam!"; "It makes sense" -> "Ima smisla" (not "pravi smisao"); "It is what it is" -> "Šta je, tu je". Currency: "10 000 vona", no conversion. Korean address words (oppa, unni) only if the pack marks fandom context; else "brate", "seko", or drop.

## 5. Idiom, humor, slang, profanity
- Translate the effect: "piece of cake" -> "mačji kašalj"; "I'm dead" (laughing) -> "Umirem" / "Ne mogu više"; "No way!" -> "Ma nema šanse!".
- Profanity: Netflix: never censor; equivalent severity. Serbian swearing is frequent in speech, so written force must match the English, not exceed it. Scale (confidence: medium): mild "dođavola, joj, majku mu" < medium "sranje", "jebi ga", "jebote" (common filler) < strong "jebem ti...", "koji kurac", "pička". Default: "damn" -> "dođavola"; "shit!" -> "sranje!"; "fuck!" -> "jebote!"; "what the fuck" -> "koji kurac" only at top intensity.
- Accepted loanwords: "okej", "lajk / lajkovati", "kul", "vlog", "strim", "jutjuber", "fan"; "stori" for Instagram story (confidence: low). Serbian adapts spelling phonetically ("strim", "jutjub" in running text); keep brand names in original form ("YouTube", "Instagram").

## 6. Sensitive terminology (flag only; never decide publication)
- Roma: "Rom, Romkinja, Romi"; "Ciganin" is widely considered derogatory.
- Disability: "osoba sa invaliditetom" (not "invalid", "hendikepiran") (confidence: medium).
- LGBT+: "gej", "lezbejka", "biseksualac/biseksualka", "trans osoba"; "homoseksualac" clinical; "peder" a slur unless reclaimed in the source.
- Race: "crnac" traditional, contested (confidence: low); "osoba tamne puti" cautious.
- Politics: Kosovo (Serbian official "Kosovo i Metohija"; independence disputed) and wartime names are highly loaded; mirror the English, flag every occurrence. The language name itself (Serbian/Croatian/Bosnian) is sensitive; never write "srpskohrvatski" unless the English does.

## 7. Typography and numbers (Netflix Serbian guide unless noted)
- Quotes „ “ (low-high, no inner spaces); nested ’ ’. Titles in quotes, not italics.
- Two speakers: hyphen without space, on the second speaker's line only ("Gde si?" / "-Kod kuće."); max one speaker per line. This Netflix rule overrides the generic "- " on both lines.
- Ellipsis "…" (U+2026); not at a split between continuous subtitles; mid-sentence start "…i onda" (no space).
- Numbers: one to ten in words, above ten numerals; sentence-initial in words. Decimal comma "23,99"; no separator up to 9999; space from five digits "10 000". Currency after amount: "23,99 $" / "23,99 dolara". Metric units.
- Dates "20.2.2004."; year followed by a period in text ("Olimpijada 2004."); ordinals with period ("5. maj"). 24-hour time; "14.30" or "14:30", pick one per file (confidence: low).
- Lowercase months, weekdays, nationality adjectives ("korejski"); capital inhabitant nouns ("Korejac, Korejka"). Acronyms without periods.
- Diacritics are mandatory: never "dj" for đ, never "c" for č/ć. Digraphs: all-caps "LJUBAV", title case "Ljubav", "Džon".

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
    - keep clitics (sam, je, se, mi, ga, li) on the line of their clause
    - do not split noun + adjective, number + unit, first name + surname
    - two speakers - hyphen without space on the second line only
    - Latin digraphs lj nj dž count as two characters
  source: https://partnerhelp.netflixstudios.com/hc/en-us/articles/115002813348-Serbian-Timed-Text-Style-Guide
  confidence: high
```
- 42 / 2 / 17 from the Netflix Serbian guide (fetched 2026-11-09); durations from Netflix general requirements. count_spaces follows project convention (medium). Digraph counting is a Latin-script consequence, not a Netflix rule.

## 9. YouTube
- Language "Serbian", code "sr" (language-config.md; YouTube transcript list confirms "sr"). Third-party lists also show "Serbian (Latin)" and "Serbian (Cyrillic)" entries; their codes (likely sr-Latn / sr-Cyrl) are not verified (confidence: low). Plain "sr" carries no script, so Latin text under "sr" is acceptable but ambiguous; if a "Serbian (Latin)" entry exists in Studio, prefer it. Korean UI label expected "세르비아어" (not verified in Studio). Encoding UTF-8 (č ć đ break under Windows-1250 mismatches).

## 10. Quality red flags
- Croatian or ijekavian forms (item 4.4); "što" for "what"; infinitive constructions everywhere.
- Masculine participles for a female speaker/addressee; "-li/-le" mismatch; singular participle with polite Vi.
- Misplaced clitics; "je" not last in the cluster.
- Missing diacritics, "dj" for đ, "neznam".
- Cyrillic letters mixed into the Latin file (look-alike Cyrillic "а", "о", "е").
- English spelling of names where the Glossary or established Serbian form says otherwise ("Seoul" vs "Seul").
- False friends (item 14); "jedan" for "a"; possessive on body parts.
- Profanity level shifted. Back-checker and specialist must check: gender agreement, address form, clitic order, Croatian leakage, profanity level, name forms.

## 11. Default decisions for the language-specialist
- Audience: plural "vi". Peers, family, partners, children: "ti". Strangers, service roles, upward hierarchy: "Vi" with plural participle.
- Unknown gender: rephrase; else masculine + flag (intent_flag if intent-relevant). Mixed/unknown group: "-li".
- Register: standard ekavian + colloquial vocabulary and particles; no Croatian forms.
- Names: Glossary > established Serbian exonym (Seul) > Glossary/terminology table for persons; else flag.
- Profanity: same force; "kurac/pička" level only at top intensity.

## 12. Confidence and limits
- Subtitle limits: high (Netflix Serbian guide). count_spaces: medium.
- Native review needed (low/medium): Vi agreement with adjectives and lowercase "vi"; vocative and transcription of Korean names (Serbian phonetic vs RR, fandom practice); Busan/Pusan; loanword spelling ("stori"); profanity scale; "crnac" status; feminine job nouns; time format; YouTube "Serbian (Latin)" entry and code.
- Pravopis srpskoga jezika itself was not opened; transcription rules come from secondary sources and Serbian Wikipedia usage.
