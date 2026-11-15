---
language: Swedish
language_ko: 스웨덴어
language_code: sv
profile_file: swedish (스웨덴어).md
rank_tier: 3
created: 2026-11-08
sources:
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/216014517-Swedish-Timed-Text-Style-Guide (Netflix Swedish guide: 42 chars/line, 2 lines, 17 CPS adult, hyphen without space for 2nd speaker, numbers 1-10 spelled out, double quotes / single inside, U+2026 ellipsis without spaces mid-sentence, acronyms without periods, mr/mrs lowercase without period, match swearing severity, omit fillers, reference svenska.se and Isof)
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements (min 5/6 s, max 7 s per event)
  - https://en.wikipedia.org/wiki/T%E2%80%93V_distinction_in_the_world%27s_languages (du-reformen: du to everyone except royalty; partial ni revival; verbs dua/nia)
  - https://en.wikipedia.org/wiki/Hen_(pronoun) (hen in SAOL 2015; Språkrådet: hen as subject and object, hens possessive, advises against henom; alternatives den, plural, repeat noun)
  - https://www.svt.se/nyheter/inrikes/ett-ord-som-vacker-irritation (Språkrådet positive toward hen but advises care in use)
  - https://www.sverigesradio.se/artikel/6123110 (SAOL 14, 2015: advise svart, rom, same instead of neger, zigenare, lapp)
  - https://en.wikipedia.org/wiki/Quotation_mark (Swedish uses ”…” for opening and closing; ’…’ secondary; »…» possible)
  - https://en.wikipedia.org/wiki/Decimal_separator (Sweden: decimal comma; space-grouped thousands in example)
  - https://babbel.com/en/magazine/tell-the-time-in-swedish (halv = half before the next hour; 24-hour clock, colon common in writing)
  - https://regeringen.se/contentassets/5b473488ef174cff9d6dc405f9da6f1b/myndigheternas-skrivregler (Språkrådet, Myndigheternas skrivregler: sections on wrongly split compounds 7.2, clock times 9.2, figures vs words 9.1, quotes 10.11; table of contents verified, body text not machine-readable)
  - https://watchingtheswedes.com/2019/04/14/25-swedish-false-friends/ (false friends list)
  - https://blogs.transparent.com/swedish/?p=6744 (false friends: eventuellt, aktuell, semester)
overall_confidence: medium
native_review_recommended: false
native_reviewed: false
---

# Swedish (스웨덴어): English -> Swedish translation profile

## 1. Target variety and audience
- Standard Swedish of Sweden (rikssvenska), spelling per SAOL / svenska.se (the Netflix Swedish guide defers to Svenska Akademiens ordböcker and Isof).
- Audience: Sweden (main), Swedish-speaking Finland, other Nordic viewers. Avoid Finland-Swedish-only words and dialect spellings.
- Swedish viewers have very high English proficiency and know many English loans: keep established loans, never English syntax.

## 2. Register and address
- Since the 1960s du-reformen, "du" is used to almost everyone except royalty (Wikipedia T-V). Default: "du" to one person, "ni" to the viewers as a group ("Hej allihopa! Vad tycker ni?").
- "Ni" to a single person is marked: it can sound distant, old-fashioned or, in service talk, extra-polite (a "partial ni revival"). Use only if the context pack marks a formal or institutional segment (confidence: medium).
- Mapping context-pack cues: age hierarchy, honorific level, deference to teachers, bosses, in-laws or elders -> still "du". Show respect with politeness formulas: "Skulle du kunna…?", "Får jag…?", "gärna", "tack". Do not add titles + surname; Swedes address teachers and bosses by first name. Intimacy shows through particles and nicknames, not pronoun choice.
- A source switch "let's drop the formalities" has no pronoun equivalent: render the speech act ("Vi kan väl strunta i formaliteterna", "Kalla mig bara X").
- Royalty: "Ers Majestät" / third-person title only.

## 3. Pronouns, gender and number
- Two noun genders: en (common) and ett (neuter). "It" follows the noun: "The video? It's great" -> "Videon? Den är grym" (en) vs "Klippet? Det är grymt" (ett).
- Adjective agreement: indefinite ett-noun -t ("ett stort hus"), plural/definite -a ("stora hus", "det stora huset"); predicative too: "Barnen är trötta" (The kids are tired), "Rummet är rent".
- Numeral "one" agrees: "en video" / "ett klipp" (Netflix writes 1-10 out, so the gender always shows).
- Not pro-drop; subjects always present. Dummy "det": "It's raining" -> "Det regnar".
- Person nouns that reveal sex: pojkvän/flickvän, sångare/sångerska, värd/värdinna. Neutral: "kompis", "vän", "partner", "kollega", "person". Resolve sex from intent/decision log; if unknown use the neutral noun and add it to the specialist's question list.
- Singular "they": known non-binary person -> "hen" (subject and object), "hens" (possessive); avoid "henom" (Språkrådet). For an unknown-sex individual Språkrådet prefers rephrasing ("personen", "den", plural) over a default "hen"; use "hen" there only if the speaker's own style is gender-inclusive (confidence: medium).
- Generic "you" -> "man" ("Man vet aldrig") or generic "du" (both natural in speech).

## 4. English -> Swedish contrasts (core)
1. **Reflexive possessive sin/sitt/sina.** Cause: English "his/her/their" does not say whose. Example: "He called his mom" -> "Han ringde sin mamma" (his own) vs "Han ringde hans mamma" (another man's). Prevention: check the referent in the intent file; a third-person possessive referring to the clause subject must be sin/sitt/sina, agreeing with the possessed noun (sin bil, sitt hus, sina vänner).
2. **Maternal vs paternal kin.** Cause: grandma, grandpa, aunt, uncle are unmarked in English. Swedish must choose: mormor/farmor, morfar/farfar, moster/faster, morbror/farbror. Example: "My grandma raised me" -> "Mormor uppfostrade mig" (= mother's mother). Prevention: look for the side in the context pack (intent, relationship cues, the Korean kin term such as 외할머니 vs 할머니). If absent, put it on the specialist's question list. Neutral fallbacks exist only for aunt/uncle: "tant" / "onkel" (colloquial or slightly old-fashioned; confidence: medium). Grandparents have no neutral word.
3. **Verb-second (V2) and adverb placement.** Cause: English "Yesterday I went…". Swedish inverts: "Igår gick jag" (not "Igår jag gick"). In subordinate clauses negation and sentence adverbs precede the verb: "…att jag inte vill" (not "att jag vill inte"); main clause "Jag vill inte".
4. **No progressive.** "I'm eating" -> "Jag äter"; emphasis "Jag håller på att äta"; posture verbs carry ongoing action in speech: "I'm sitting here gaming" -> "Jag sitter och spelar"; "She's lying in bed scrolling" -> "Hon ligger och scrollar". Note "Jag håller på att somna" = I'm about to fall asleep.
5. **Future and "will".** Present for planned future: "I'll call you tomorrow" -> "Jag ringer dig imorgon". Prediction "kommer att" ("Det kommer att regna"); intention "ska". Never "vill" (= want) for "will".
6. **Modal particles.** Cause: English uses intonation or "you know, right, I guess". Swedish: ju (shared knowledge), väl (assumption, seeking agreement), nog (probably), ba/bara, då, alltså. Examples: "I told you, right?" -> "Jag sa ju det"; "You're coming, right?" -> "Du kommer väl?"; "I guess it's fine" -> "Det är nog okej". One particle per clause; the wrong one changes stance.
7. **Answering negative questions.** "Don't you like it?" - "Yes, I do!" -> "Gillar du det inte?" - "Jo!" ("Ja" is wrong here).
8. **Definite suffix and double definiteness.** "the house" -> "huset"; "the big house" -> "det stora huset"; possessives take no definite suffix: "my new phone" -> "min nya mobil" (not "min nya mobilen").
9. **Compounds are one word (särskrivning is an error).** Splitting changes meaning: "sjuksköterska" (nurse) vs "sjuk sköterska" (sick nurse). Brand/acronym compounds take a hyphen: "YouTube-kanal", "tv-serie" (confidence: medium on case of items like "k-pop-låt"; check svenska.se).
10. **False friends.** eventually -> "till slut / så småningom" (eventuellt = possibly); actually -> "faktiskt / egentligen" (aktuell = current); semester (school term) -> "termin" (semester = vacation); kind -> "snäll" (kind = cheek); gift -> "present" (gift = married/poison); fabric -> "tyg" (fabrik = factory); sensible -> "förnuftig" (sensibel = sensitive); fun -> "kul / roligt".
11. **Genitive without apostrophe.** "Minji's dog" -> "Minjis hund"; names ending in s/x/z: "Jonas bil" or "Jonas' bil" (confidence: medium). Keep Korean names exactly as in SOURCE_EN/glossary.
12. **Lowercase where English capitalizes.** Weekdays, months, nationalities, languages: "på måndag", "i november", "en koreansk serie", "hon pratar koreanska", "koreaner".
13. **Clock times.** "halv tre" = 2:30 (half before three). "at half past two" -> "halv tre" or "14:30"; use digits when the English gives digits.
14. **English loan verbs.** Conjugate as Swedish -a verbs: "chilla" -> "chillade", "googla" -> "googlade", "streama" -> "streamade" (confidence: medium per word, check svenska.se). Never English inflection ("jag streamed").

## 5. Idiom, humor, slang, profanity
- Translate the function: "piece of cake" -> "lätt som en plätt"; "not my cup of tea" -> "inte min grej"; "break a leg" -> "lycka till!". Puns: Swedish pun only if the specialist offers one; otherwise keep the point and flag.
- Netflix: omit fillers (huh, yeah, well). Keep spoken markers only where they carry character: "typ", "asså", "liksom", "ba".
- Established YouTube loans: "cringe", "random", "vibe", "najs", "crush", "chill", "okej", "sorry". Swedish casual: "grymt" (awesome), "sjukt" (insanely), "kul", "pinsamt" (awkward/embarrassing), "mysigt" (cozy). "Fika" only for an actual coffee-and-snack break.
- Profanity (Netflix: equal severity, never censor). Swedish swearing is mainly devil/hell-based: "damn" -> "fan" / "jäklar" (milder); "shit" -> "skit" / "fan"; "fuck!" -> "fan!" or "fuck" (common in youth speech); "fucking" (intensifier) -> "jävla"; "what the fuck" -> "vad fan"; "hell" -> "helvete"; "asshole" -> "rövhål / skitstövel". "Satan", "jävla helvete" are strong; do not escalate. Mapping confidence: medium.
- "Oh my god" -> "herregud / gud" (mild in usage).

## 6. Sensitive terminology
- SAOL 14 (2015) advises "svart" instead of "neger", "rom" instead of "zigenare", "same" instead of "lapp"; "negerboll" removed (use "chokladboll").
- Migration: "invandrare" is neutral-official; "person med utländsk bakgrund" is careful usage; "blatte" is a slur unless clearly self-referential (flag) (confidence: medium).
- Identity: "hen", "icke-binär", "transperson", "transkvinna / transman", "homosexuell", "bög" and "flata" (reclaimed self-labels, insults otherwise), "bi", "queer". "transvestit" and "transsexuell" outdated for identity. "komma ut" = come out.
- Health: "funktionsnedsättning" preferred over "handikapp" (confidence: medium); "suicid" vs "självmord" (both used; confidence: low); "mongo", "CP" as insults are highly offensive.
- Religion, royalty: flag jokes to the specialist; never decide publication questions.

## 7. Typography and numbers
- Two speakers: hyphen without space on each line: "-När?" / "-Aldrig!" (Netflix Swedish).
- Quotes: ”…” (same glyph U+201D opening and closing), ’…’ inside (Wikipedia; Netflix: double, single inside) (confidence: medium on glyph shape).
- Ellipsis: single U+2026, no spaces mid-sentence ("Hon ser lite…dryg ut"); no ellipsis or dash when a sentence simply continues into the next subtitle (Netflix).
- Exclamation marks allowed. No space before ? ! :.
- Numbers: 1-10 written out ("tre"), 11+ digits, sentence-initial number written out (Netflix). Decimal comma ("1,5"); thousands with a space ("10 000", no-break space if possible) (confidence: medium). Currency after the number: "50 kr", "5 000 won" (confidence: medium). Percent: "50 %" with a space (confidence: medium). Time: 24-hour "14:30" (Babbel; "14.30" is also standard; one form per video). Dates: "8 november 2026"; numeric "2026-11-08". Metric units (Netflix).
- Acronyms without periods (USA, BBC); "mr", "mrs" lowercase without period (Netflix).
- å, ä, ö are separate letters: never a/ae/o, never Danish/Norwegian æ/ø.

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
    - bottom-heavy pyramid (shorter top line), but never only one or two words on the top line
    - break after punctuation or before conjunctions (och, men, för, att, som, när) or prepositions
    - never separate article/adjective from noun, first name from surname, number from unit, or a particle verb from its particle (ringa upp, hälsa på)
    - never split a compound word across lines
    - one speaker per line; second speaker marked with hyphen without space
  source: https://partnerhelp.netflixstudios.com/hc/en-us/articles/216014517-Swedish-Timed-Text-Style-Guide (durations: https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements)
  confidence: high
```

## 9. YouTube
- Expected YouTube Studio entry: "Swedish" (sv); Korean UI label expected "스웨덴어". Neither label could be verified from a YouTube source (confidence: low). "sv" is the ISO 639-1 code and matches language-config; no regional variant needed. File encoding UTF-8 (å ä ö break in legacy encodings).

## 10. Quality red flags
- Norwegian/Danish leakage: "ikke" (inte), "også" (också), "hvad" (vad), æ/ø.
- "hans/hennes" where "sin/sitt/sina" is required; guessed mormor/farmor or moster/faster.
- V2 violations ("Igår jag gick"), "att jag vill inte".
- Calqued progressive; "vill" for "will"; "Ja" instead of "Jo".
- Wrong en/ett (den/det, adjective -t/-a, en/ett "one").
- Split compounds; apostrophe genitive ("Minji's"); capitalized weekdays/nationalities.
- False friends (eventuellt, aktuell, semester, gift); "halv tre" errors.
- "ni" to one viewer; titles + surname for elders.
- Back-checker and specialist must double-check kin terms, possessive reference, profanity severity, and that no particle or clause moved into the neighboring block.

## 11. Default decisions for the language-specialist
- Address: "ni" to viewers as a group; "du" to every individual including elders, teachers, bosses; singular "ni" only for a pack-marked formal segment.
- Respect toward elders: du + "skulle du kunna / tack / gärna".
- Unknown sex: neutral noun (kompis, partner, personen); known non-binary: hen/hens.
- Kin side: use the Korean kin term recorded in the intent/context pack. If still unknown: aunt/uncle -> "tant"/"onkel"; grandparent -> set intent_flag, pick paternal "farmor/farfar" only as the lowest-risk guess when the line cannot be rephrased with a name (confidence: low).
- Loanwords: keep if established in Swedish YouTube speech, otherwise Swedish.
- Profanity: match severity, prefer the "fan/jävla" family over literal sexual terms.

## 12. Confidence and limits
- High (Netflix Swedish + general requirements): limits, CPS, durations, speaker hyphen, number spelling, ellipsis, acronyms.
- Medium: singular "ni" revival; hen for unknown sex; quote glyph; thousands space, "50 %", currency position; hyphenated compounds like k-pop; loan-verb forms; profanity mapping; "tant/onkel" as neutral fallback; "funktionsnedsättning", "person med utländsk bakgrund", "blatte".
- Low: "suicid" vs "självmord"; grandparent fallback choice; YouTube Studio labels (English and Korean UI); Swedish text length relative to English (no source found).
- Myndigheternas skrivregler body text could not be read (PDF); time, percent and quote rules rest on secondary sources.
- Native review useful for slang, profanity mapping and the kin fallback; not required before first use.
