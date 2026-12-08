---
language: Italian
language_ko: 이탈리아어
language_code: it
profile_file: italian (이탈리아어).md
rank_tier: 2
created: 2026-11-08
sources:
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/215349898 (Netflix Italian Timed Text Style Guide: 42 chars/line, 2 lines, 17 CPS adult / 13 children, quotes, ellipsis U+2026, dialogue hyphen, numbers, currency, profanity, "Ok", "Beh/Mah", italics; change log last entry 2025-10-17)
  - https://backlothelp.netflix.com/hc/en-us/articles/215349898 (older mirror of the same guide)
  - https://backlothelp.netflix.com/hc/en-us/articles/215758617 (Netflix general requirements: 2 lines max, min duration 5/6 s, max 7 s)
  - https://tg24.sky.it/cronaca/2023/03/20/schwa-accademia-della-crusca/ (Accademia della Crusca opinion for the Corte di Cassazione: no asterisk or schwa; feminine job titles encouraged)
  - https://www.languagemagazine.com/2023/04/14/italian-language-watchdog-rejects-gender-neutral-symbols/ (same opinion, English summary)
  - https://www.mim.gov.it/documents/20182/8782792/m_pi.AOODPIT.REGISTRO+UFFICIALE%28U%29.0001784.21-03-2025.pdf (2025 Education ministry circular excluding asterisk/schwa from school communications)
  - https://www.linkiesta.it/2025/10/tu-lei-voi-quale-pronome-scegliere-risponde-la-crusca/ (Crusca answer on tu / Lei / voi; full text not retrievable, 403)
  - https://www.studenti.it/scrivere-accento-apostrofo-errori.html (accent vs apostrophe rules: qual è, po', monosyllables)
  - https://developers.google.com/youtube/data/reference/rest/v3/i18nLanguages/list (YouTube language list endpoint; Italian entry not fetched)
overall_confidence: medium
native_review_recommended: false
native_reviewed: false
---

# Italian (이탈리아어): English -> Italian translation profile

## 1. Target variety and audience
- Standard Italian (italiano standard / neo-standard), Latin script, per language-config. Write the spoken neo-standard used by national YouTubers and dubbing, not literary Italian and not a regional variety.
- Audience: Italy, Italian-speaking Switzerland (Ticino), San Marino, diaspora. Avoid strongly regional words and syntax (avoid Roman "daje", Milanese "sbatti", southern singular "voi" of courtesy, Tuscan "noi si va") unless the context pack marks a deliberate regional voice.

## 2. Register and address
- Default for creator videos: informal spoken neo-standard (colloquial but correctly spelled).
- Address system: "tu" (informal singular), "Lei" (formal singular, grammatically 3rd person: "Come sta?"), "voi" (plural for everyone, formal and informal). English "you" marks none of this, and the verb ending changes with each choice ("vieni / viene / venite").
- Speaker to the audience: default "voi" (plural): "Ragazzi, oggi vi faccio vedere…". Use singular "tu" toward the viewer only if the pack shows a one-to-one chummy style (common in tutorials: "Prendi la padella…"); keep it for the whole video. Never "Lei" toward viewers.
- Between people in the video, map the pack's cues: friends, family (including parents and grandparents), partners, peers, children, colleagues of similar age -> tu. Strangers, shop staff, customers, doctors, teachers (from students), much older non-family people, first meetings in a formal setting -> Lei. Young people meeting each other casually use tu immediately.
- Asymmetric pairs are normal (doctor gives "tu" to a child, gets "Lei" back). A switch Lei -> tu ("Diamoci del tu") is a marked event: only where the decision log shows it.
- Capital "Lei" is optional in modern use; use lowercase "lei" in subtitles except where ambiguity with "she" would confuse (confidence: medium).

## 3. Pronouns, gender and number
- Pro-drop: subject pronouns are normally omitted; the verb ending carries person ("Sono stanca" = I'm tired). An explicit "io/tu/lui" signals contrast or emphasis; adding them everywhere is a calque.
- Gender agreement reaches the SPEAKER and LISTENER: adjectives ("stanco/stanca", "pronto/pronta", "sicuro/sicura"), essere-auxiliary participles ("sono andato/andata", "mi sono svegliata"), and participles after object clitics ("L'ho vista" = I saw her). English "I", "you" hide gender: check the pack's speaker profile before every first-person adjective or participle.
- With "Lei", agreement follows the real person: "Lei è stato gentile" (to a man), "Lei è stata gentile" (to a woman).
- "they": "loro" (often dropped). Mixed or unknown groups take masculine plural ("Sono arrivati"); all-female groups feminine ("Sono arrivate"). Singular "they" for a known person: gender from the pack; for an anonymous person use "questa persona", "qualcuno" or rephrase. No established neutral pronoun; schwa/asterisk forms ("amicə", "amic*") are rejected by the Crusca: use only if the pack shows the person's own usage, and flag.
- Gendered nouns: "amico/amica", "il mio ragazzo / la mia ragazza" (= boyfriend/girlfriend), "compagno/compagna" (partner, also classmate). English "partner" -> "partner" is used but sounds bureaucratic; unknown gender -> rephrase ("la persona con cui esco") and list for the specialist.
- Feminine job titles for women: "la ministra", "l'avvocata", "la sindaca" are encouraged by the Crusca; "dottoressa", "professoressa" are standard.

## 4. English -> Italian contrasts (core)
1. **you = tu / Lei / voi**. Example: "Do you want some?" -> "Ne vuoi?" (tu) / "Ne vuole?" (Lei) / "Ne volete?" (voi). Prevention: section 2 per speaker pair; check imperatives too ("Guarda!" / "Guardi!" / "Guardate!") and clitics ("ti / La / vi").
2. **Speaker gender in agreement**. Example: "I was so scared" -> "Ho avuto tanta paura" (neutral) vs "Ero terrorizzata" (female). Prevention: gender from the pack; if unknown, prefer avere + noun constructions ("mi ha fatto paura").
3. **Passato prossimo vs imperfetto; avoid passato remoto**. English simple past hides aspect. Example: "I lived in Seoul when I met him" -> "Abitavo a Seul quando l'ho conosciuto". "Andai", "fu" in a vlog sounds literary or regional. Also "know" changes with tense: "l'ho conosciuto" (I met him) vs "l'ho saputo" (I found out).
4. **"for/since" -> "da" + present**. Example: "I've been doing this for five years" -> "Lo faccio da cinque anni", not "Ho fatto questo per cinque anni" (calque, implies it ended).
5. **Articles and possessives**. Italian puts the article before possessives: "my friend" -> "il mio amico" (the one) vs "un mio amico" (a friend of mine); singular unmodified close kin drop it ("mia madre", "mio fratello") but "la mia mamma", "i miei fratelli" keep it. Body parts use the article: "Mi sono rotto il braccio" (not "ho rotto il mio braccio").
6. **Clitics "ne", "ci" and combinations**. English "some/of it/there" become clitics: "I have three" -> "Ne ho tre"; "I've been there" -> "Ci sono stato/stata"; "I'll give it to him" -> "Glielo do". Missing clitics ("Ho tre di loro") are AI calques.
7. **Congiuntivo**. After "penso che, credo che, voglio che, prima che, sebbene, senza che": "I think he's right" -> "Penso che abbia ragione"; "I want you to come" -> "Voglio che tu venga". Speech sometimes uses indicative, but a missing congiuntivo reads as an error in subtitles. Hypotheticals: "If I had known, I would have come" -> "Se l'avessi saputo, sarei venuto/venuta".
8. **False friends**. "actually" -> "in realtà / in effetti" ("attualmente" = currently); "eventually" -> "alla fine" ("eventualmente" = possibly); "library" -> "biblioteca" ("libreria" = bookshop); "sensible" -> "sensato" ("sensibile" = sensitive); "argument" (fight) -> "litigio" ("argomento" = topic); "parents" -> "genitori" ("parenti" = relatives); "college" -> "università" ("collegio" = boarding school); "to pretend" -> "fingere" ("pretendere" = demand); "educated" -> "istruito" ("educato" = polite); "confident" -> "sicuro di sé" ("confidente" = confidant); "excited" -> "emozionato / gasato" ("eccitato" can be sexual); "magazine" -> "rivista" ("magazzino" = warehouse).
9. **Calques**. "That makes sense" -> "Ha senso" (never "Fa senso" = it's disgusting); "to apply for" -> "candidarsi / fare domanda" (not "applicare per"); "realize" -> "rendersi conto / accorgersi" ("realizzare" in this sense is a criticized anglicism); "definitely" -> "sicuramente / assolutamente sì" (bare "assolutamente" is ambiguous; add sì/no).
10. **Discourse markers**. "like" -> "tipo", "so" -> "quindi / allora", "you know" -> "sai / capito", "I mean" -> "cioè", "anyway" -> "comunque / vabbè", "literally" -> often drop, "Oh my god" -> "Oddio / Mamma mia" (avoid stock "Oh mio Dio" dubbing feel). Translate the function; drop when CPS requires.
11. **Accent vs apostrophe and elision**. "è" (is) vs "e" (and); "sì" (yes) vs "si"; "dà" vs "da"; "né" vs "ne"; "perché, poiché, sé, né" take the acute accent ("perchè" is wrong); "po'" not "pò"; "qual è" has no apostrophe. Indefinite article: "un amico" (m) vs "un'amica" (f). Capital "È", never "E'". Prevention: back-checker scans these strings.
12. **Diminutives and augmentatives carry tone**. English "little", "huge", "awful" often become suffixes: "un attimino" (just a sec, softening), "un regalino" (a little gift), "un macchinone" (a big flashy car), "una giornataccia" (an awful day). Use them to match intent and save characters; do not add them where English is neutral.
13. **Text expansion**. Italian usually runs longer than English (confidence: low; no source for a percentage), yet the CPS limit stays 17. Prevention: rely on pro-drop, clitics, "tipo", "un sacco", short verbs; drop fillers before meaning.
14. **Proper nouns, places, culture**. Korean names: keep the romanization of the approved English. Italian exonyms: "la Corea del Sud", "Seul" (Italian spelling, confidence: medium), "a Seul", "in Corea". Nationality adjectives AND people nouns are lowercase ("i coreani", "un'americana"). School levels: "middle school" -> "le medie", "high school" -> "il liceo / le superiori", "senior year" -> "l'ultimo anno". Units -> metric unless the number matters (Netflix guide). Currency names are invariable: "10.000 won", "dieci dollari", "12.345 euro".

## 5. Idiom, humor, slang, profanity
- Idioms: translate the effect ("a piece of cake" -> "una passeggiata"; "break a leg" -> "in bocca al lupo" (reply "crepi"); "it's raining cats and dogs" -> "piove a dirotto"). Puns: rebuild only if the specialist proposes one; else keep the point and flag.
- Profanity: never censor; keep equivalent severity (Netflix Italian guide). Approximate scale (confidence: medium): "damn" -> "cavolo / accidenti / porca miseria"; "shit" (interjection) -> "merda / cazzo"; "fuck" (interjection) -> "cazzo"; "what the fuck" -> "ma che cazzo"; "fuck you" -> "vaffanculo"; "asshole" -> "stronzo/stronza" (gendered); "pissed off" -> "incazzato/incazzata". "cavolo", "caspita" match English "gosh/dang".
- Blasphemy ("bestemmia", e.g. "porco dio") is a separate, far more offensive category in Italy: never introduce it; even "Madonna!" as an exclamation can sound irreverent or regional.
- Censored source (beeped): replace the last three letters with asterisks ("ca***", "fanc***") per Netflix.
- Loanwords used as-is in Italy: ok (written "Ok/ok"), weekend, like, follower, vlog, spoiler, crush, coming out, outfit, cringe, live, YouTuber. Anglicisms are invariable in the plural ("i follower", not "i followers").

## 6. Sensitive terminology
- LGBTQ: "gay", "lesbica", "bisessuale/bi", "persona trans", "fare coming out"; "omosessuale" is neutral-formal; "transessuale" dated/clinical; slurs ("frocio", "finocchio") only if the English has a matching slur and intent confirms it.
- Disability: "persona con disabilità" preferred; avoid "handicappato", "portatore di handicap" (outdated), "diversamente abile" (criticized euphemism) (confidence: medium).
- Race and migration: "nero/nera" is accepted; "di colore" is considered outdated or offensive by many Afro-Italians (confidence: medium); "extracomunitario" and "clandestino" are politically loaded; prefer "migrante" when the English is neutral; flag.
- Religion: Catholic references are everyday ("santo cielo") but irreverent use is sensitive (see bestemmia). Do not conflate "musulmano" and "islamista".
- Suicide: "suicidarsi", "togliersi la vita"; avoid "commettere suicidio" (calque, criminalizing).
- Gender-inclusive writing: schwa/asterisk rejected by the Crusca (2023) and excluded from school communications (MIM 2025); default to doubled forms ("ragazzi e ragazze") or collective nouns ("le persone"); flag if the creator's own usage suggests inclusive forms.

## 7. Typography and numbers
- Quotation marks: straight double quotes without inner spaces, single quotes for nested quotes (Netflix Italian guide). Guillemets « » are print style, not used here.
- No space before ? ! : ; (unlike French).
- Ellipsis: single character "…" (U+2026); for pauses of 2 s+ or interruptions; no ellipsis/dash when a sentence simply continues into the next subtitle; avoid "…!" and "…?".
- Dialogue: "- " (hyphen + space) at the start of each speaker's line, one speaker per line, each line a complete sentence.
- Numbers: one to ten in words, above ten in numerals; a number starting a sentence in words. Thousands separator only from five digits ("1500", "12.345"). Decimal comma "2,5" (standard Italian norm; the Netflix guide gives no decimal rule). Time: 24-hour with colon, no leading zero ("9:30", "14:00"), no AM/PM. Dates: "2 gennaio 2025"; days and months lowercase. Ordinals "1°", "2ª". Percent "15%".
- Currency: name spelled out ("tre dollari", "12.345 euro"); symbol with space above ten only for space ("12.345 €").
- Interjections: "Beh", "Mah" (not "Be'", "Ma'"); "Ok/ok" (not "OK", "Okay").
- Acronyms without periods (BBC, USA). Abbreviations: "sig.", "sig.ra", "dott.", "dott.ssa".
- Capitals keep accents ("È", "PERCHÉ"). Italics for foreign words not in Treccani and for titles (per Netflix).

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
    - keep one line unless it exceeds 42 characters
    - prefer a bottom-heavy shape; never leave only one or two words on the top line
    - break after punctuation, before conjunctions or prepositions, at clause boundaries
    - never separate article or preposition-article (del, nella) from the noun
    - never separate a clitic cluster from its verb (glielo do, ne ho) or auxiliary from participle
    - never separate a number from its unit or currency, or sig./dott. from the name
  source: https://partnerhelp.netflixstudios.com/hc/en-us/articles/215349898
  confidence: high
```
(42 chars, 2 lines, 17 CPS adult from the Netflix Italian guide; durations from https://backlothelp.netflix.com/hc/en-us/articles/215758617. The 20 CPS value applies to SDH only. Break rules beyond the first two are standard practice, confidence: medium.)

## 9. YouTube
- Use "Italian" with code "it" (language-config). The YouTube Studio label and the Korean UI label ("이탈리아어", presumably) were not verified in this session; the i18nLanguages API page was found but its Italian entry was not fetched. No regional variant is needed. File encoding: UTF-8 (accented vowels à è é ì ò ù, "…").

## 10. Quality red flags
- tu/Lei/voi mixing within a pair; "Lei" or singular "tu" toward the audience without pack support.
- Masculine default for a female speaker ("sono pronto" said by a woman); wrong participle agreement after "l'ho / li ho".
- Passato remoto in casual speech; "per cinque anni" for ongoing duration; missing congiuntivo.
- Subject pronouns (io, tu, lui) in every sentence.
- False friends and calques (4.8-4.9), especially "fa senso", "attualmente", "eventualmente", "realizzare".
- Spelling: "perchè", "pò", "qual'è", "E'", "un'amico", "OK", "followers"; three dots instead of "…"; space before "?"; decimal point.
- Back-checker and specialist must double-check: speaker gender, address form, tense aspect, profanity/blasphemy level.

## 11. Default decisions for the language-specialist
- Address: audience = voi; peers, family, partners = tu; strangers, professionals, elders outside family = Lei.
- Unknown gender: rephrase to avoid agreement; mixed/unknown groups masculine plural; for an individual never guess: list it.
- Casual speech: pro-drop, tipo/cioè/comunque, diminutives where the tone is soft; keep congiuntivo.
- Vocabulary: national neo-standard; anglicism only if common in Italy, invariable plural.
- Numbers, quotes, punctuation: section 7.

## 12. Confidence and limits
- Subtitle limits and typography come from the official Netflix Italian guide (confidence: high).
- Medium: profanity mapping, "di colore" and disability term status, lowercase "lei" default, "Seul" spelling, line-break rules beyond Netflix's text.
- Low: text expansion percentage (no source).
- Crusca tu/Lei/voi answer not readable (403); address defaults rely on general usage. YouTube Studio label and Korean UI label unverified.
- Native review optional; useful for slang/profanity intensity and the voi-vs-tu default toward viewers.
