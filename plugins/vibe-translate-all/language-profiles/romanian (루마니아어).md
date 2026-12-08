---
language: Romanian
language_ko: 루마니아어
language_code: ro
profile_file: romanian (루마니아어).md
rank_tier: 3
created: 2026-11-08
sources:
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/220294068-Romanian-Timed-Text-Style-Guide (Netflix Romanian guide: 42 chars, 2 lines, 17 CPS adult / 13 children, comma-below Ș ș Ț ț not cedilla, „ ” and « », U+2026 ellipsis, "- " dialogue, numbers 1-10 in words, thousands "1.000", profanity, DOOM3 + dexonline as references, avoid needless anglicisms)
  - https://backlothelp.netflix.com/hc/en-us/articles/215758617 (Netflix general requirements: min 5/6 s, max 7 s per event)
  - https://wals.info/valuesets/45A-rom (WALS: three politeness levels in Romanian pronouns)
  - https://en.wiktionary.com/wiki/dumneata (dumneata: intermediate, rather rare today)
  - https://fpet.sheffield.ac.uk/rom/dumneavoastră (dumneavoastră takes 2nd-person plural verb)
  - https://www.bzi.ro/dea-sau-de-a-cand-si-cum-se-scrie-cu-cratima-5106249 (hyphen before article on foreign words: "show-ul" vs "trendul")
  - https://www.cncd.ro/wp-content/uploads/2022/06/HOTARAREA-230-2011.pdf (CNCD decision on the DEX definition of "țigan")
  - https://adevarul.ro/stiri-interne/evenimente/academia-romana-va-modifica-cuvintele-tigan-si-931409.html (Romanian Academy revising "țigan"/"jidan" entries)
  - https://www.rferl.org/a/moldova-russia-romanian-language-bill-parliament/32298099.html (Moldova 2023: "Moldovan language" replaced by "Romanian language" in legislation)
  - https://support.google.com/youtube/answer/2797468?hl=en (YouTube Help; lists "română" in the Help language selector only)
overall_confidence: medium
native_review_recommended: true
native_reviewed: false
---

# Romanian (루마니아어): English -> Romanian translation profile

## 1. Target variety and audience
- Standard Romanian (limba română literară) as codified by DOOM3 (Romanian Academy) and dexonline.ro, the references named by the Netflix Romanian guide. Latin script with ă â î ș ț; ș ț always with comma below (U+0219, U+021B), never cedilla ş ţ (U+015F, U+0163).
- Audience: Romania and the Republic of Moldova (one literary standard; Moldova's 2023 law also names it "Romanian"), plus diaspora (Italy, Spain, UK, Germany). Avoid Moldovan-only Russian loans and very local Bucharest or regional slang; prefer slang that reads in both countries.

## 2. Register and address
- Three levels that English "you" hides (WALS): "tu" (intimate singular, 2sg verb), "dumneata" (intermediate, 2sg verb; rare today, sounds old-fashioned or condescending), "dumneavoastră" (polite; 2pl verb even for one person: "Știți unde e?" = "Do you know where it is?"). Plural "voi" for any group of familiars.
- Creator -> audience: "voi" plural ("Salut, tuturor!", "Spuneți-mi în comentarii", "Abonați-vă!"). "Dumneavoastră" to viewers sounds like a bank or TV news; use only if the pack shows the creator addressing viewers formally.
- Mapping context-pack cues: friends, siblings, partners, same-age peers, adult to child -> "tu". Strangers, service staff, teachers, bosses, clearly older non-relatives addressed deferentially -> "dumneavoastră" + 2pl verb. Child to own parents/grandparents -> "tu" (deference by vocabulary, not pronoun) (confidence: medium; some older families use "dumneata/dumneavoastră").
- Pronouns are usually dropped but the verb ending still shows the level: "Ce faci?" (tu) vs "Ce faceți?" (dvs. or voi). Fix one level per speaker pair in the decision log; switch only where the pack shows the relationship changing.
- Avoid the abbreviation "dvs." in subtitles except under CPS pressure; lowercase "dumneavoastră" in dialogue (confidence: medium).

## 3. Pronouns, gender and number
- Compound past ("am mers", "ai văzut") is gender-neutral, but adjectives and participles after "a fi" agree: "Sunt obosit / obosită" (I'm tired, m/f), "Ai fost sigur / sigură?" (were you sure?). English "I'm so happy" forces speaker gender; "Are you ready?" forces addressee gender. Take both from the pack.
- Polite "dumneavoastră" takes a plural verb but a singular adjective matching the real person: "Sunteți obosită?" (formal, to a woman).
- Plural: masculine for any group with a man ("Am fost speriați"), feminine only for all-female groups ("Am fost speriate"); "ei / ele" for "they".
- Strongly pro-drop: "Am plecat" not "Eu am plecat". Overt "eu / tu" marks contrast; adding them from English is a calque.
- Singular "they" / unknown gender: no established neutral pronoun. Rewrite with verbs that do not agree, "persoana respectivă", or nouns ("omul"). If impossible, masculine default and put it on the specialist's list (confidence: medium).

## 4. English -> Romanian contrasts (core)
1. **Gendered adjectives/participles for I/you.** Ex.: "I was shocked" -> "Am fost șocată" (f) / "șocat" (m); "You're crazy!" -> "Ești nebună!" / "nebun!". Prevention: check speaker and addressee gender in the pack before every predicate adjective.
2. **tu / voi / dumneavoastră.** Ex.: "Can you help me?" -> "Mă ajuți?" (tu) / "Mă ajutați?" (voi or dvs.) / "Mă puteți ajuta, vă rog?" (formal). Prevention: section 2 mapping, one form per pair, logged.
3. **"Excited" false friend.** "I'm so excited!" -> "Abia aștept!" / "Sunt super entuziasmată!"; never "Sunt excitat(ă)" (= sexually aroused). Prevention: hard rule; back-checker flags "excitat".
4. **Numeral + "de" and numeral gender.** When the last two digits are 00 or 20-99 a noun needs "de": "19 ani" but "20 de ani", "100 de abonați", "115 lei", "1.000 de woni". "Doi băieți / două fete", "un an / o lună", "doisprezece / douăsprezece". Prevention: check every number + noun.
5. **Enclitic definite article and case.** "the video" -> "videoclipul"; "the girl's mom" -> "mama fetei" (genitive-dative ending + article). Foreign words with silent or non-Romanian endings take a hyphen: "show-ul", "site-ul", but "trendul", "vlogul", "clipul". Prevention: attach articles; hyphen only per the DOOM rule.
6. **Possessive articles al/a/ai/ale and names.** "Minho's friend" -> "prietenul lui Minho"; "a friend of Minho's" -> "un prieten al lui Minho"; female names ending in -a decline: "mama Mariei"; foreign female names not ending in -a use "lui": "mama lui Jisoo" (confidence: medium). Prevention: gender from the pack; check every "of / 's".
7. **Subjunctive "să".** English infinitive / "want X to" -> "să" clause: "I want you to come" -> "Vreau să vii"; "Should I go?" -> "Să merg?". Prevention: "să" + subjunctive whenever English has "to + verb" after want/need/try/should; "să" stays with its verb.
8. **Clitic doubling and clitic clusters.** "I love Maria" -> "O iubesc pe Maria"; "Give it to me" -> "Dă-mi-l!"; "He told me" -> "Mi-a zis". Prevention: double animate "pe" objects with a clitic; clusters keep their hyphens.
9. **Double negation.** "I didn't tell anyone anything" -> "N-am zis nimănui nimic". Prevention: every "ni-" word needs "nu" on the verb.
10. **Presumptive and spoken contractions.** English "I guess / must have" -> "O fi uitat" (he must have forgotten), "Oi fi greșit eu" (maybe I was wrong). Casual speech uses written contractions "n-am", "nu-i", "c-a", "într-o". Prevention: presumptive for speculation in casual lines; contractions with hyphen, never apostrophe.
11. **Vocative in address.** "Mom, look!" -> "Mamă, uite!"; "Come on, man" -> "Hai, frate / bă" ("bă" is rough, peers only); feminine "Ioano". Korean given names stay in nominative ("Minji, vino!") (confidence: medium).
12. **False friends.** "eventually" -> "până la urmă" (not "eventual" = possibly); "actually" -> "de fapt" (not "actual" = current); "sensible" -> "rezonabil" (not "sensibil" = sensitive); "library" -> "bibliotecă" (not "librărie" = bookshop); "sympathetic" -> "înțelegător" (not "simpatic" = likeable); "fabric" -> "material" (not "fabrică" = factory); "comprehensive" -> "cuprinzător" (not "comprehensiv" = understanding).
13. **Calques.** "That makes sense" -> "Are sens" (prescriptively not "Face sens"); "I realized" -> "Mi-am dat seama" (not "Am realizat" = achieved); "Have a good time" -> "Distracție plăcută!"; "Oh my God" -> "Doamne!". Netflix: no anglicism where Romanian has a word ("antrenor", not "trainer").
14. **Korean names and places, culture.** Exonyms: "Seul", "Coreea de Sud". Others: Glossary first, then Revised Romanization ("Busan", "Jeju"), surname first, no Romanian diacritics added to Korean names. Currency stays "woni" ("10.000 de woni"); kinship terms ("oppa", "unnie") only in fandom context marked by the pack, else "fratele mai mare" or drop.

## 5. Idiom, humor, slang, profanity
- Translate the effect: "piece of cake" -> "floare la ureche"; "I'm dead" (laughing) -> "Mor de râs / Am murit"; "no way!" -> "Nu zău! / Serios?!"; "cringe" -> "jenant" or the loan "cringe" (youth).
- Profanity (Netflix: never censor, match severity). Scale: mild "la naiba", "drace", "fir-ar" < medium "dracu'", "rahat", "căcat" < strong "pula", "pizda", "futu-i", "du-te-n pizda mă-tii", "morții mă-tii" (insulting someone's dead relatives is extremely offensive). Default: "damn" -> "la naiba"; "shit!" -> "rahat!"; "what the hell" -> "ce naiba / ce dracu'"; "fuck!" -> "futu-i!" only at top intensity in the pack (confidence: medium on middle tier).
- Accepted loanwords: "ok", "like", "share", "vlog", "challenge", "fan", "trend", "story" (Instagram); keep brand names as written.

## 6. Sensitive terminology (flag only; never decide publication)
- Roma: "țigan" is marked pejorative since the 2012 DEX revision after CNCD Decision 230/2011; use "rom / romi / romă". "Jidan" is an antisemitic slur; use "evreu".
- LGBT+: "gay", "lesbiană", "persoană bisexuală / trans / non-binară". Slurs: "poponar", "bulangiu". "Homosexual" as a noun sounds clinical.
- Disability: "persoană cu dizabilități" (older official "persoană cu handicap"; "handicapat" used as insult). Mental health: avoid "nebun" for clinical conditions.
- Moldova: the language is "limba română" (2023 law); "limba moldovenească" is politically loaded. Mirror the English and flag.
- Religion: majority Orthodox vocabulary ("biserică", "preot"); render other faiths with their own terms, no Orthodox defaults.

## 7. Typography and numbers (Netflix Romanian guide unless noted)
- Diacritics: Ș ș Ț ț comma below only; ă â î never dropped ("fata" = the girl vs "fată" = girl; "peste" = over vs "pește" = fish).
- Quotation marks „ ” without inner spaces; nested « ». No space before ? or !; never "?!" combined.
- Ellipsis U+2026; mid-sentence start "…și apoi" without space. Dialogue: "- " per speaker. Spaced en dash " – " for parenthesis (common Romanian practice; confidence: medium).
- Numbers: one to ten in words; above ten numerals; spelled-out at sentence start. Thousands separator period "1.000"; decimal comma "2,5" (confidence: medium, not in guide). Time "ora 14:30" or "14.30", 24-hour (confidence: low). Dates "8 noiembrie 2026". Percent "50%". Metric units.
- Capitalization: lowercase for months, weekdays, languages, nationality adjectives AND inhabitant nouns ("coreenii", "un român", "limba coreeană", "luni").
- Hyphen (cratimă) in "s-a", "într-o", "dă-mi-l" is part of the word group: never break a line at it.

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
    - bottom-heavy shape, but never only one or two words on the top line
    - break at syntactic and semantic boundaries
    - never break inside a hyphenated clitic group (s-a, într-o, dă-mi-l)
    - keep "nu", "să", prepositions and possessive "al/a/ai/ale" with the following word
    - do not split numeral + "de" + noun, first name + surname
    - each speaker on its own line starting with "- "
  source: https://partnerhelp.netflixstudios.com/hc/en-us/articles/220294068-Romanian-Timed-Text-Style-Guide
  confidence: high
```
- 42 / 2 / 17 from the Netflix Romanian guide (fetched 2026-11-08); durations from Netflix general requirements. count_spaces follows the project convention (medium). Clitic and "de" line-break rules derive from Romanian orthography, not Netflix.

## 9. YouTube
- Language "Romanian", code "ro" (matches language-config.md). Korean UI label expected "루마니아어"; neither label nor code was verified inside YouTube Studio this session (YouTube Help only showed "română" in its own UI selector). No regional variant needed for Moldova.
- Encoding UTF-8. Comma-below ș ț are not in Windows-1250 / ISO-8859-2 (those have only cedilla forms); a non-UTF-8 save converts or breaks them.

## 10. Quality red flags
- Cedilla ş ţ or missing diacritics (ă â î ș ț stripped).
- Masculine adjective for a female speaker/addressee; plural gender mismatch with group.
- tu / dumneavoastră drift; "dumneavoastră" to a YouTube audience; "dumneata" by default.
- "excitat" for excited; "am realizat" for realized; "face sens"; "eventual", "actual" mistranslations.
- Missing "de" after 20+ ("20 ani"), "doi fete"; missing clitic doubling; English-style overt "eu".
- English quotes "…", three dots "...", "?!"; capitalized "Coreeni", "Luni" mid-sentence.
- Profanity tier shifted up or down.
- Back-checker and specialist must check: gender agreement, address level, numerals, false friends, diacritics.

## 11. Default decisions for the language-specialist
- Audience: "voi". Peers, family, partners, children: "tu". Strangers, service roles, upward hierarchy: "dumneavoastră".
- Unknown gender: rewrite to avoid agreement; else masculine + flag (intent_flag if intent-relevant). Mixed/unknown group: masculine plural.
- Names: Glossary > exonym (Seul) > Revised Romanization.
- Speculation ("I guess", "probably"): "probabil" or presumptive in casual lines.
- Profanity: same force; strong tier only at top intensity in the pack.
- Sensitive terms: community-preferred form from section 6, flagged.

## 12. Confidence and limits
- Subtitle limits: high (official Netflix Romanian guide); count_spaces medium (project convention).
- Native review recommended (low/medium): "tu" to parents default; lowercase "dumneavoastră" in dialogue; "lui" with foreign female names; nominative for Korean given names in address; profanity middle tier; decimal comma and time format (not in Netflix guide); spaced en dash; neutral-gender strategies.
- YouTube Studio label/code ("Romanian"/"ro", "루마니아어") not verified inside Studio.
- DOOM3 itself was not opened; the hyphen-article rule relies on a secondary source citing DEX/DOOM. The current DEX wording for "țigan" was not checked beyond 2011-2012 reports.
