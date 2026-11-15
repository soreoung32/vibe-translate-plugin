---
language: Greek
language_ko: 그리스어
language_code: el
profile_file: greek (그리스어).md
rank_tier: 3
created: 2026-11-08
sources:
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/235511047-Greek-Timed-Text-Style-Guide (Netflix Greek guide: 42 chars, 2 lines, 17 CPS adult / 13 children; double quotes without spaces; U+2026; hyphen without space for two speakers; numbers 1-10 in words; decimal comma, thousands period; date "23 Απριλίου 2016"; time 8:30; currency in words; metric units; ";" as question mark; accent on weak pronouns "τού"; final -ν rule; phonological transliteration "Johnny -> Τζόνι"; Korean names keep source order; internationally known names not transliterated; profanity not censored; references Triantafyllides dictionary, Grammar of Modern Greek)
  - https://backlothelp.netflix.com/hc/en-us/articles/215758617 (Netflix general requirements: min 5/6 s, max 7 s per event)
  - https://r12a.github.io/scripts/grek/el (Greek orthography notes: « » as print default, ";" question mark normalisation U+037E -> U+003B, ano teleia, final sigma, tonos dropped in all caps / kept on initial capital, dialytika never dropped, tonos vs oxia normalisation)
  - https://en.wikipedia.org/wiki/Greek_diacritics (monotonic system, tonos and dialytika)
  - https://www.pbs.org/newshour/world/greece-legalizes-same-sex-civil-marriage-in-landmark-parliamentary-vote (same-sex civil marriage, 15 Feb 2024)
overall_confidence: medium
native_review_recommended: true
native_reviewed: false
---

# Greek (그리스어): English -> Greek translation profile

## 1. Target variety and audience
- Standard Modern Greek (Κοινή Νεοελληνική) as used in Greece and Cyprus, **monotonic** orthography (one accent mark, the tonos, plus dialytika). Never polytonic, never katharevousa forms, never Greeklish (Greek in Latin letters).
- Spelling reference: Triantafyllides dictionary and the school Grammar of Modern Greek (listed by Netflix). Where spelling variants exist (αδερφός / αδελφός), pick one per file.
- Viewers: Greece and Cyprus plus diaspora. Avoid Cypriot-only or regional dialect words.

## 2. Register and address
- English "you" hides **εσύ** (2nd singular, informal) vs **εσείς** (2nd plural, used both for several people and as the polite singular). "Can you help me?" -> "Με βοηθάς;" (εσύ) / "Μπορείτε να με βοηθήσετε;" (εσείς, polite or plural).
- Polite εσείς to one person: verb plural, but predicate adjectives often stay singular and gendered: "Είστε κουρασμένος;" (Are you tired? to one man). Do not write "κουρασμένοι" for a single person (confidence: medium).
- Creator -> audience: plural is natural and not formal here: "Γεια σας, παιδιά!" (Hi, guys!), "Γράψτε μου στα σχόλια!" (Tell me in the comments). "παιδιά" (lit. "kids") is the standard casual group address.
- Mapping context-pack cues: friends, family, partners, peers, younger people, and most young colleagues -> εσύ. Strangers, staff, customers, teachers/bosses with deferential speech, clearly older non-family adults -> εσείς. Greeks switch to εσύ fast; switch only where the pack shows it ("Να μιλάμε στον ενικό;" = "Shall we use εσύ?").
- Respect for elders without εσείς: "κύριε Κιμ" (Mr Kim, vocative), "κυρία Λι"; within family "γιαγιά", "θείε" + εσύ.
- Casual speech level: drop learned (katharevousa) words in spoken videos: "ποτέ" not "ουδέποτε" (never), "τώρα" not "επί του παρόντος" (now), "λοιπόν" freely.

## 3. Pronouns, gender and number
- Three genders, agreement on articles, adjectives and passive participles. First person reveals the speaker's gender: "I'm tired" -> "Είμαι κουρασμένος" (male) / "κουρασμένη" (female); "I'm ready" -> "έτοιμος / έτοιμη". Take the speaker's gender from the context pack; never default silently.
- "friend" -> "φίλος / φίλη", "cousin" -> "ξάδερφος / ξαδέρφη", "teacher" -> "δάσκαλος / δασκάλα". "partner" -> "σύντροφος" works for any gender (grammatically masculine), but "ο σύντροφός μου" leans male to readers.
- Pro-drop subject: verb ending carries person ("Πήγα" = I went). Overt "εγώ" = contrast only.
- Object clitics are obligatory where English uses "it/him/her": "I saw it" -> "Το είδα". Clitic before finite verbs, after imperatives: "Πες μου" (tell me), "Δώσ' το μου" (give it to me).
- Singular "they" (non-binary): no established neutral pronoun; options are rephrasing with name, or plural "αυτοί/αυτά", or the person's own stated choice. If unknown, use the name and put it on the specialist's question list (confidence: low).
- Mixed or unknown groups take masculine plural ("φίλοι").

## 4. English -> Greek contrasts (core)
1. **Speaker/addressee gender in agreement.** English "I'm so excited", "you look tired" carry no gender; Greek participles must: "Φαίνεσαι κουρασμένη" (you look tired, to a woman). Prevention: check every predicate adjective and participle against the pack's speaker/addressee.
2. **Question mark = ";".** "Are you OK?" -> "Είσαι καλά;". Never "?" in Greek text. English semicolon -> period, comma or ano teleia "·" (rare in subtitles; prefer period).
3. **Aspect in past, future and subjunctive.** English simple past/future hide it: "I watched it every day" -> "Το έβλεπα κάθε μέρα" (imperfective) vs "I watched it yesterday" -> "Το είδα χθες" (perfective); "I'll write" -> "θα γράψω" (once) vs "θα γράφω" (repeatedly/ongoing); "I want to tell you" -> "θέλω να σου πω" (not "να σου λέω"). Prevention: decide single vs repeated/ongoing from the intent.
4. **Tonos and homograph pairs.** Every polysyllabic word takes the tonos; monosyllables do not, except interrogative "πού / πώς" (where / how) vs "που / πως" (that) and "ή" (or) vs "η" (the). "Πού είσαι;" (Where are you?) vs "Ξέρω πως είσαι εδώ" (I know that you're here). Weak pronoun accent when it refers to the following word: "Η μητέρα τού είπε" (Netflix). All-caps text drops tonos (ΕΛΛΑΔΑ) but keeps dialytika. Prevention: accent check on every line.
5. **Final -ν of articles and "δεν/μην".** "τον/την/έναν/δεν/μην" keep -ν before vowels and κ, π, τ, ξ, ψ, μπ, ντ, γκ, τσ, τζ; drop it before β, γ, δ, ζ, θ, λ, μ, ν, ρ, σ, φ, χ (Netflix): "τον πατέρα", "τη μητέρα", "δε θέλω / δεν ξέρω". Masculine "τον" always keeps -ν in practice (confidence: medium).
6. **Article before names; vocative for address.** "Jimin said" -> "Ο Τζιμίν είπε"; "I saw Minji" -> "Είδα τη Μίντζι". Greek names change in vocative: "Γιάννη!" not "Γιάννης!". Foreign names are indeclinable; the article marks case and gender.
7. **Transliteration of Korean names and places.** Netflix: phonological transliteration into Greek letters, source order kept ("Κιμ Μίντζι"). Greek lacks /dʒ/, /tʃ/, /b/, /d/, /g/ letters: Ji -> "Τζι", Chan -> "Τσαν", Busan -> "Πουσάν", Daegu -> "Ντεγκού"; Seoul -> "Σεούλ". Internationally known names stay in Latin (BTS, Samsung, YouTube). Glossary overrides (confidence: medium for individual spellings).
8. **Diminutives as warmth.** Greek marks affection and softening with -άκι, -ίτσα, -ούλα ("ένα καφεδάκι" = a little coffee, friendly); English "a quick coffee", "sweetie" (Sifianou: diminutives signal informal politeness). Use them for casual warmth the pack shows; never in serious or formal speech.
9. **Particle "ρε" and "μωρέ".** Spoken Greek marks familiarity/annoyance with "ρε" ("Έλα ρε!" = Come on!/No way!). English has no equivalent marker. Acceptable among peers; rude toward strangers or elders.
10. **Emphasis by word order and clitic doubling.** English stress ("I did NOT say that") -> "Αυτό δεν το είπα"; "I love THIS one" -> "Αυτό το λατρεύω". Do not copy English SVO with "εγώ" everywhere.
11. **False friends.** "sympathetic" -> "συμπονετικός" (not "συμπαθητικός" = likeable); "apology" -> "συγγνώμη" (not "απολογία" = defence plea); "sensible" -> "λογικός" (not "ευαίσθητος" = sensitive); "agony" -> "πόνος, μαρτύριο" ("αγωνία" = anxiety/suspense); "pathetic" -> "αξιολύπητος" ("παθητικός" = passive); "eventually" -> "τελικά" ("ενδεχομένως" = possibly).
12. **Calques.** "That makes sense" -> "Λογικό" ("Βγάζει νόημα" is a common anglicism; acceptable in very casual speech only, confidence: low); "I'm excited" -> "Ανυπομονώ" (I can't wait) rather than "Είμαι ενθουσιασμένος" for anticipation; "It is what it is" -> "Αυτά είναι" / "Τι να κάνουμε"; "Take care" -> "Να προσέχεις".
13. **Culture references.** Currency written out: "10.000 γουόν" (won; spelling confidence: low), "δολάρια", "ευρώ"; no conversion. Korean address words ("oppa", "unnie") only if the pack marks a fandom context; otherwise name or "μεγάλε/αδερφέ" as casual address.

## 5. Idiom, humor, slang, profanity
- Translate the effect: "piece of cake" -> "παιχνιδάκι"; "I'm dead" (laughing) -> "Πέθανα στα γέλια"; "No way!" -> "Έλα ρε! / Αποκλείεται!"; "cringe" stays "κρίντζ" or "cringe" among young viewers (confidence: low).
- Netflix: never censor, match severity. Scale (confidence: medium): mild "να πάρει, ουφ, άντε" < medium "γαμώτο (damn, very common), σκατά (shit)" < strong "γαμώ / γάμα το (fuck), άντε γαμήσου (fuck off), μαλάκα (as insult)". "μαλάκα" between close friends is a friendly vocative ("dude"); only use where the pack shows that intimacy.
- Loanwords that stay: "βίντεο", "σχόλια" (comments), "λάικ", "κανάλι", "subscribe/εγγραφή", "vlog", "OK / οκ".

## 6. Sensitive terminology (flag only; never decide publication)
- North Macedonia: "Βόρεια Μακεδονία" (Prespa Agreement name); "Σκόπια" for the country is politically loaded. Istanbul: Greek standard "Κωνσταντινούπολη" (confidence: medium). Cyprus terminology ("Northern Cyprus" etc.) is loaded: mirror the English, flag.
- Roma: "Ρομά" neutral/official; "τσιγγάνοι" common but sometimes pejorative; "γύφτοι" is a slur.
- LGBTQ+: "γκέι", "ομοφυλόφιλος" (more formal/clinical), "λεσβία", "αμφιφυλόφιλος", "τρανς", "ΛΟΑΤΚΙ+". Slurs: "πούστης"; "αδερφή" (literally "sister") is also a slur for a gay man, so check context when it appears in translation of "sister". Same-sex civil marriage legal since February 2024; the Orthodox Church opposed it, so the topic stays loaded.
- Migration: "μετανάστες", "πρόσφυγες"; "λαθρομετανάστες" (illegal immigrants) is loaded; use "παράτυποι μετανάστες" for "undocumented".
- Disability: "άτομα με αναπηρία" (ΑμεΑ) preferred; "καθυστερημένος" (retarded) is a slur.

## 7. Typography and numbers
- Question mark ";" (U+003B; U+037E normalises to it). Ellipsis "…" (U+2026); none when a sentence continues into the next subtitle; "…text" with no space when a subtitle starts mid-sentence (Netflix).
- Quotes: Netflix prescribes double quotation marks without spaces, single quotes nested. Use “ ” consistently; do not mix with « » (the print convention, r12a) within a file (confidence: medium).
- Two speakers: hyphen with NO space: "-Έλα εδώ." / "-Έρχομαι." (Netflix).
- Numbers: 1-10 in words ("δύο", "τρία"), numerals above; sentence-initial numbers in words. Decimal comma "6,8"; thousands period "100.000". Ordinals "1ος, 1η, 1ο". Decades "δεκαετία του '90". Percent: "τοις εκατό" preferred, "%" allowed when short of space.
- Dates: "23 Απριλίου 2016" (month in genitive, capitalised). Time "8:30"; times in dialogue in words ("στις τρεις"); "π.μ. / μ.μ." allowed.
- Metric units "χλμ.", "εκ.", "μ.", "κιλά"; Fahrenheit -> Celsius (Netflix).
- Capitals: months and weekdays capitalised ("Δευτέρα"); nationality nouns capitalised ("Κορεάτης"), adjectives and language names lowercase ("κορεατικός", "τα κορεατικά").
- Abbreviations: "κ." / "κος" (Mr), "κα" (Mrs), "π.χ.", "κλπ."; acronyms without periods (ΗΠΑ).
- Script hygiene: final sigma "ς" only word-finally; no Latin lookalike letters (o, A, B, E, H, K, M, N, P, T, X, Y) inside Greek words; tonos characters from the Greek block, not polytonic oxia.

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
    - do not separate article from noun or clitic pronoun from its verb (θα το, να μου, δεν το)
    - do not end a line with θα, να, δεν, μην, ας
    - do not split number + unit, given name + surname
    - each speaker on its own line starting with "-" and no space
  source: https://partnerhelp.netflixstudios.com/hc/en-us/articles/235511047-Greek-Timed-Text-Style-Guide
  confidence: high
```
- 42 / 2 / 17 from the Netflix Greek guide (fetched 2026-11-08); durations from Netflix general requirements. count_spaces follows project convention (medium). Clitic/particle line-end rules are typographic practice, not Netflix text (confidence: medium).
- Greek tends to run longer than English (inflection, articles before names). Shorten by dropping overt pronouns and "πολύ"-type fillers, not meaning.

## 9. YouTube
- Language "Greek", code "el" (language-config.md). Korean UI label expected "그리스어", Greek UI "Ελληνικά". Not verified inside YouTube Studio in this session; no official YouTube Help list was retrieved. No regional variants needed. Encoding UTF-8 (Windows-1253 / ISO-8859-7 files show mojibake).

## 10. Quality red flags
- "?" instead of ";"; missing or extra tonos; πού/που, πώς/πως, ή/η confusion; polytonic marks or oxia code points.
- Wrong gender on first-person participles; εσύ/εσείς drift within a pair; "κουρασμένοι" for a single polite addressee.
- Wrong aspect ("θα γράφω" for a single act); missing object clitic ("Είδα" for "I saw it" where needed).
- Missing article before names; nominative instead of vocative ("Γιάννης!").
- Greeklish, Latin lookalike letters, medial "ς", Korean names in Latin when not internationally known.
- False friends of item 11; katharevousa words in casual speech; "ρε/μαλάκα" toward strangers.
- Back-checker and specialist must check: gender agreement, aspect, accent marks, address form, profanity level.

## 11. Default decisions for the language-specialist
- Audience: 2nd plural with "παιδιά". Peers, family, partners: εσύ. Strangers, staff, upward hierarchy: εσείς (+ "κύριε/κυρία" + name).
- Speaker gender unknown: rephrase to avoid gendered participles ("Βαρέθηκα" = I'm bored/tired of it; "Ανυπομονώ") and flag.
- Friend of unknown gender: "ένα άτομο που ξέρω" or name; flag if romance is ambiguous.
- Names: Glossary > established Greek exonym (Σεούλ) > phonological Greek transliteration; internationally known brands in Latin.
- Profanity: same force; strong words only at top intensity in the pack.
- Sensitive terms: section 6 neutral forms, flagged.

## 12. Confidence and limits
- Subtitle limits: high (Netflix Greek guide). count_spaces: medium.
- Native review recommended: quote style (“ ” vs « »); singular adjective with polite εσείς; "τον" before consonants; singular "they" strategy; profanity scale and "μαλάκα" use; individual Korean name spellings (Ντεγκού, Μίντζι, γουόν); "Βγάζει νόημα" acceptability; Κωνσταντινούπολη default; slang loanwords ("κρίντζ").
- YouTube Studio labels ("Greek" / "그리스어") not verified inside Studio.
- No scholarly source on εσύ/εσείς was fetched; section 2 relies on standard grammar knowledge (confidence: medium).
