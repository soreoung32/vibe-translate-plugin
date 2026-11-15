---
language: Norwegian
language_ko: 노르웨이어
language_code: no (written standard: Bokmål, nb)
profile_file: norwegian (노르웨이어).md
rank_tier: 4
created: 2026-11-09
sources:
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/216015647-Norwegian-Timed-Text-Style-Guide (42 chars/line, 2 lines, 17 CPS adult, hyphen without space for speakers, 1-12 spelled out, decimal comma, space in 5+ digit numbers, straight double/single quotes in examples, U+2026 ellipsis, acronyms without periods, lowercase titles, match profanity severity; references sprakradet.no, ordbok.uib.no, ordnett.no, antirasistisk.no, skeivungdom.no)
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements (min 5/6 s, max 7 s per event)
  - https://en.wikipedia.org/wiki/T%E2%80%93V_distinction_in_the_world%27s_languages (polite De/Dem has more or less disappeared in speech and writing; du is used)
  - https://sprakradet.no/wp-content/uploads/notat-etter-horinga-2022.pdf (Språkrådet 2022 hearing: hen admitted into Bokmål and Nynorsk norm, June 2022)
  - https://snl.no/anførselstegn (Norwegian typography preferably uses «»)
  - https://www.skatteetaten.no/skattekartet/praksis/sprak/skrive/skriveregler/klokkeslett/ (clock times 08:00 with colon)
overall_confidence: medium
native_review_recommended: true
native_reviewed: false
---

# Norwegian (노르웨이어): English -> Norwegian translation profile

## 1. Target variety and audience
- Write Bokmål (language-config decision), spelling per Bokmålsordboka (ordbok.uib.no, cited by Netflix). Bokmål is the written standard of the large majority; Nynorsk is not used here.
- Use moderate, mainstream Bokmål. Optional forms (feminine -a: "boka"/"boken", "jenta"/"jenten") are both correct; choose one style per file and keep it (default: "jenta", "boka", but "en" as article: confidence: low).
- Audience: Norway. Viewers have high English proficiency; keep established loans, never English syntax.

## 2. Register and address
- Polite "De/Dem" has more or less disappeared (Wikipedia T-V). Default: "du" to one person, "dere" to viewers ("Hei, alle sammen! Hva synes dere?"). Never use "De": it sounds archaic, ironic or bureaucratic.
- Mapping context-pack cues: age hierarchy, honorific level, deference to elders, teachers, bosses -> still "du" and first names. Express respect lexically: "Kan du…?", "Kunne du…?", "vær så snill", "takk", "gjerne". Do not add "herr/fru + surname" unless the English uses a title.
- A switch like "let's drop the formalities" has no pronoun equivalent: render the act ("Bare kall meg X").
- Intimacy and teasing show through particles (§4.6), nicknames and slang, not pronouns.

## 3. Pronouns, gender and number
- Three noun genders in Bokmål (en/ei/et; ei-words may take "en"). "It" follows the noun: "The video? It's sick" -> "Videoen? Den er rå" vs "Klippet? Det er rått".
- Adjective agreement: et-noun -t ("et stort hus"), plural/definite -e ("store hus", "det store huset"); predicative: "Barna er slitne" (The kids are tired).
- Not pro-drop; subject always present. Dummy "det": "It's raining" -> "Det regner".
- Sex-marked person nouns: kjæreste is neutral (boyfriend/girlfriend), but "venninne" (female friend) vs "venn"; "sangerinne" (older). Neutral: "venn", "kompis", "partner", "kjæreste", "person". Resolve sex from intent/decision log; if unknown use the neutral noun and add to the specialist's question list.
- Singular "they": known non-binary person -> "hen" (subject/object), "hens" (possessive); in the Bokmål norm since 2022 (Språkrådet). Unknown individual: prefer "personen", "vedkommende" or rephrasing (confidence: medium).
- Generic "you" -> "man" ("Man vet aldri") or generic "du".

## 4. English -> Norwegian contrasts (core)
1. **Possessive position.** Cause: English "my phone". Spoken Bokmål normally puts the possessive after a definite noun: "mobilen min"; "min mobil" is contrastive or formal. Example: "My mom called" -> "Mamma ringte" / "Moren min ringte". Prevention: default postposed possessive in casual speech; never "min mobilen".
2. **Reflexive sin/si/sitt/sine.** "He called his mom" -> "Han ringte moren sin" (his own) vs "moren hans" (another man's). Check the referent in the intent file; agree with the possessed noun.
3. **Kin side.** English grandma/aunt/uncle are unmarked. Norwegian has side-specific mormor/farmor, morfar/farfar, moster/faster, morbror/farbror, but also neutral "bestemor/bestefar", "tante/onkel". Prevention: use the side if the context pack records it (e.g. Korean 외할머니 -> mormor); otherwise use the neutral word, no question needed.
4. **Verb-second (V2) and negation.** "Yesterday I went…" -> "I går dro jeg" (not "I går jeg dro"). Subordinate clause: "…at jeg ikke vil" (not "at jeg vil ikke"); main clause "Jeg vil ikke".
5. **No progressive.** "I'm eating" -> "Jeg spiser"; ongoing emphasis "Jeg holder på å spise"; posture verbs: "I'm sitting here gaming" -> "Jeg sitter og gamer".
6. **Modal particles.** English intonation or "you know / right / I guess" -> jo (shared knowledge), vel (assumption), nok (probably), da (softening/insisting), liksom. "I told you, right?" -> "Jeg sa jo det"; "You're coming, right?" -> "Du kommer vel?"; "Come on!" -> "Kom igjen, da!". One particle per clause; the wrong one changes stance.
7. **Future.** Planned: present ("Jeg ringer deg i morgen"); prediction "kommer til å"; intention "skal". Never "vil" as a calque of "will" (vil = want).
8. **"Jo" answers negative questions.** "Don't you like it?" - "Yes, I do!" -> "Liker du det ikke?" - "Jo!".
9. **Double definiteness.** "the big house" -> "det store huset"; with possessive: "den nye mobilen min".
10. **Compounds are one word (særskriving).** "lammelår" (leg of lamb) vs "lamme lår" (paralysed thighs). Brands/acronyms with hyphen: "YouTube-kanal", "tv-serie" (confidence: medium on rare cases; check ordbok.uib.no).
11. **False friends.** eventually -> "til slutt" (eventuelt = possibly); actually -> "faktisk/egentlig" (aktuell = current); rare -> "sjelden" (rar = weird); brave -> "modig" (brav = well-behaved); sympathetic -> "medfølende" (sympatisk = likeable); gift -> "gave" (gift = married/poison); fabric -> "stoff" (fabrikk = factory); control -> "styre" (kontrollere = check).
12. **Lowercase where English capitalizes.** "på mandag", "i november", "en koreansk serie", "hun snakker koreansk", "koreanere". Multi-word names: only first word capitalized ("Det hvite hus", Netflix).
13. **Genitive without apostrophe.** "Minji's dog" -> "Minjis hund"; names ending in s/x/z: "Jonas' hund" (confidence: medium). Korean names exactly as in SOURCE_EN/glossary.
14. **Clock "halv".** "halv tre" = 2:30. Use digits when the English uses digits.
15. **Loan verbs.** Conjugate as Norwegian -e verbs: "chille/chillet", "google/googlet", "streame/streamet" (confidence: medium per word). Never "jeg streamed".

## 5. Idiom, humor, slang, profanity
- Translate the function: "piece of cake" -> "lett som en plett"; "not my cup of tea" -> "ikke min greie"; "break a leg" -> "lykke til!". Puns: Norwegian pun only if the specialist offers one; otherwise keep the point and flag.
- Casual: "rått/sykt" (awesome/insanely), "digg" (nice), "kos/koselig" (cozy), "pinlig" (embarrassing), "kleint" (awkward), "skikkelig" (really). Established loans: "cringe", "random", "vibe", "chill", "crush", "sorry", "okei/ok".
- Profanity (Netflix: never censor, match severity). Devil/hell-based: "damn" -> "pokker/søren" (mild), "faen" (stronger); "shit" -> "dritt" / "faen"; "fucking" (intensifier) -> "jævla"; "what the fuck" -> "hva faen"; "hell" -> "helvete"; "fuck!" -> "faen!" or "fuck". "Satan", "jævla helvete" are strong; do not escalate (confidence: medium).
- "Oh my god" -> "herregud / å herregud" (mild).

## 6. Sensitive terminology
- Netflix points to antirasistisk.no (race/ethnicity) and skeivungdom.no (LGBTQ+) for current usage.
- "neger" is a slur -> "svart". "lapp" -> "same/samisk". "sigøyner" -> "rom" (and for Norwegian travellers "romanifolk/tatere" per group self-naming; flag) (confidence: medium).
- Identity: "hen", "ikke-binær", "transperson", "skeiv" (queer), "homofil", "lesbisk", "bifil", "komme ut". "homo"/"homse" can be insults unless self-referential (flag).
- Health: "funksjonsnedsettelse" preferred in careful usage (confidence: low); "selvmord" standard (confidence: low on media guidelines). "mongo" as insult is highly offensive.
- Religion, royalty, politics: flag to the specialist; never decide publication questions.

## 7. Typography and numbers
- Two speakers: hyphen without space: "-John?" / "-Han er ikke hjemme." (Netflix).
- Quotes: Netflix examples use double quotes, single inside ("…'…'…"); Norwegian print norm is «…» (SNL). Default: Netflix double quotes; keep one style per file (confidence: medium).
- Ellipsis U+2026; no ellipsis or dash when a sentence simply continues into the next subtitle (Netflix).
- Numbers: 1-12 spelled out ("en, to, tre … tolv"), 13+ digits; sentence-initial numbers spelled out except dates (Netflix). Decimal comma "1,25"; "1000" or "1 000"; "10 000" (Netflix). Percent "50 %" and currency "50 kr", "5 000 won" (confidence: medium). Time 24-hour "14:30" (Skatteetaten); "kl. 14.30" also seen; one form per file. Dates: "9. november 2026" (ordinal dot; confidence: medium). Metric units.
- Acronyms without periods (BBC, USA); lowercase titles (lord, ordfører).
- æ, ø, å are letters: never ae/oe/aa, never Swedish ä/ö.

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
    - one line if it fits in 42 characters (two lines allowed for readability)
    - bottom-heavy pyramid, but never only one or two words on the top line
    - break after punctuation or before conjunctions (og, men, for, at, som, når) or prepositions
    - never separate article/adjective from noun, first name from surname, number from unit, or a particle verb from its particle (ringe opp, finne ut)
    - never split a compound word across lines
    - one speaker per line, each line starting with a hyphen without space
  source: https://partnerhelp.netflixstudios.com/hc/en-us/articles/216015647-Norwegian-Timed-Text-Style-Guide (durations: https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements)
  confidence: high
```

## 9. YouTube
- Not verified from a YouTube source (confidence: low). Expected subtitle language entry: "Norwegian" with code "no" (ISO 639-1 macrolanguage), Korean UI expected "노르웨이어". Bokmål's own code is "nb"; if Studio also lists "Norwegian Bokmål", either is correct for this Bokmål text. Default: pick "Norwegian" (no) unless the creator's channel already uses nb. Never pick "Norwegian Nynorsk" (nn).
- File encoding UTF-8 (æ ø å break in legacy encodings).

## 10. Quality red flags
- Swedish/Danish leakage: "inte", "också", "hvad", "jag", ä/ö; Nynorsk/dialect leakage: "ikkje", "eg", "kva", "ho".
- Inconsistent feminine forms within one file ("jenta" and "jenten").
- "min mobilen"; "hans/hennes" where "sin/si/sitt/sine" is needed.
- V2 violations; "at jeg vil ikke"; "vil" for "will"; "Ja" instead of "Jo".
- Calqued progressive; split compounds; apostrophe genitive; capitalized weekdays/nationalities.
- False friends (eventuelt, aktuell, rar, brav, sympatisk); "halv tre" errors.
- Any "De/Dem" address; "herr/fru" added for Korean honorifics.
- Back-checker and specialist must double-check profanity severity, possessive reference, particle stance, and that nothing moved into the neighboring block.

## 11. Default decisions for the language-specialist
- Address: "du" to every individual, "dere" to the viewers; never "De".
- Respect toward elders: du + "kan du / takk / gjerne".
- Unknown sex: neutral noun (venn, kompis, kjæreste, personen); known non-binary: hen/hens.
- Kin side unknown: bestemor/bestefar, tante/onkel.
- Loanwords: keep if established in Norwegian YouTube speech, otherwise Norwegian.
- Profanity: match severity; prefer the "faen/jævla/helvete" family over literal sexual terms.

## 12. Confidence and limits
- High (Netflix Norwegian + general requirements): line/CPS/duration limits, speaker hyphen, number spelling, ellipsis, acronyms.
- Medium: quote style (Netflix straight vs «» print norm); hen for unknown individuals; percent/currency/date formats; hyphenated compounds; loan-verb forms; profanity mapping; ethnic group terms.
- Low: default feminine-form style; "funksjonsnedsettelse"; "selvmord" media norms; YouTube Studio labels and whether Studio offers "no", "nb" or both (English and Korean UI).
- Språkrådet pages on De/du, time and numbers could not be fetched directly; those rules rest on secondary sources.
- Native review recommended (tier 4): slang, particles, profanity mapping, feminine-form choice.
