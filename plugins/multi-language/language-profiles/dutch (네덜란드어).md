---
language: Dutch
language_ko: 네덜란드어
language_code: nl
profile_file: dutch (네덜란드어).md
rank_tier: 3
created: 2026-11-08
sources:
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/215350158-Dutch-Timed-Text-Style-Guide (Netflix Dutch guide: 42 chars/line, 2 lines, 17 CPS adult, hyphen without space for 2nd speaker, numbers 1-10 spelled out, single quotes ‘ ’, U+2026 ellipsis, no semicolons and no exclamation marks, m'n/z'n for unstressed pronouns, avoid Anglicisms but keep established English words, Onze Taal as reference)
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements (min 5/6 s, max 7 s)
  - https://nos.nl/l/2441838 (Taalunie: use the person's own pronoun; "die" for a non-binary person; hen/hun seen as confusing)
  - https://onzetaal.nl/nieuws-en-dossiers/weblog/hoe-andere-landen-worstelen-met-genderneutrale-taal (hen and die as proposed neutral pronouns)
  - https://www.vlaanderen.be/taaladvies/decimale-getallen-decimalen-decimaalteken-punt-komma (decimal comma; space or point as thousands separator)
  - https://webwoordenboek.nl/kenniscentrum/welke-aanhalingstekens-bij-citeren (no fixed rule single/double quotes; be consistent)
  - https://www.cbs.nl/nl-nl/corporate/2016/43/termen-allochtoon-en-autochtoon-herzien (CBS replaced allochtoon/autochtoon with migratieachtergrond, 2016)
  - https://www.hartvannederland.nl/politiek/artikelen/cbs-stopt-met-termen-westers-niet-westers (CBS dropped westers/niet-westers, 2021)
overall_confidence: medium
native_review_recommended: false
native_reviewed: false
---

# Dutch (네덜란드어): English -> Dutch translation profile

## 1. Target variety and audience
- Standard Dutch as written in the Netherlands (Algemeen Nederlands, NL usage), spelling per the Woordenlijst (Groene Boekje); Netflix Dutch guide defers to Onze Taal for open questions.
- Audience: Netherlands (main), Flanders (Belgium), Suriname, learners. Avoid Flemish-only forms (gij/ge, "goesting", "ambetant", "plezant") and strong regional slang; Flemish viewers read NL Dutch without trouble.
- Dutch viewers have high English proficiency and read along with the audio: keep wording close to the English where natural, but never keep English syntax.

## 2. Register and address
- YouTube convention in NL: viewers as a group = "jullie" ("Hoi allemaal, hoe gaat het met jullie?"); one viewer = "je". "u" to viewers only if the context pack marks a formal or institutional segment.
- Inside the video: je/jij for friends, family (parents and, in most NL families, grandparents), partners, peers, colleagues, online contacts. "u" for strangers in service/official roles, doctors, police, elderly strangers, first business contact (confidence: medium; NL uses je much more widely than Flanders or Germany).
- Mapping context-pack cues: deference inside a close relationship (older sibling, senior friend, parents) -> je; deference to a distant or professional superior -> u. Dutch has no respectful "je": express respect through politeness formulas ("zou je...", "mag ik...", "even"), not through u. A source switch from formal to casual ("drop the honorifics") -> "Zeg maar je" / "Je mag me tutoyeren".
- je vs jij: unstressed "je" by default; stressed "jij/jou" only for contrast ("Jíj zei het, niet ik" -> "Jij zei het, niet ik"). Same for "m'n/z'n" (unstressed) vs "mijn/zijn" (stressed), per Netflix Dutch guide.
- Fix one form per speaker pair for the whole video; log it in the decision log.

## 3. Pronouns, gender and number
- Two genders for articles: de-words and het-words ("de vriend", "het meisje"). Attributive adjective takes -e except after een/geen with het-words ("een leuk filmpje", "het leuke filmpje"). Pronoun for de-word things is "hij" ("De camera? Hij doet het niet"), not "het".
- "het meisje" is grammatically neuter but colloquially referred to with "ze/zij": "Dat meisje? Ze is aardig" (not "het is aardig").
- Person nouns that mark sex: vriend/vriendin, buurman/buurvrouw, leraar/lerares, zanger/zangeres. Neutral: "partner", "collega", "leerkracht", "persoon", "iemand". Resolve sex from intent/decision log; if unknown use the neutral noun and add it to the specialist's question list.
- Singular "they" for a known non-binary person: "die" (Taalunie advice; "hen/hun" also used but confusable with plural). For an unknown-sex individual: rephrase with "die persoon", the name, or "iemand"; do not use "hen" as a default.
- Generic "you" -> "je" ("Je weet maar nooit"); "men" is written/formal only.
- Not pro-drop, but casual speech drops "dat/het" at sentence start: "Weet ik niet", "Klopt" (fine in subtitles).

## 4. English -> Dutch contrasts (core)
1. **vriend/vriendin = boyfriend/girlfriend.** Cause: "mijn vriend / mijn vriendin" usually means a partner. Example: "I went with my friend" -> "Ik ging met mijn vriendin" (reads "my girlfriend"). Prevention: platonic -> "een vriendin van me", "een maat/vriend van me"; romantic -> "mijn vriend/vriendin". Check the relationship in the intent file every time.
2. **Progressive and "be + adjective".** Cause: no -ing form. Example: "I'm eating" -> "Ik ben aan het eten"; "I'm sitting here gaming" -> "Ik zit te gamen". Experiencer states use hebben: "I'm cold" -> "Ik heb het koud" ("Ik ben koud" = I'm cold-hearted); "I'm hungry" -> "Ik heb honger"; "I'm right" -> "Ik heb gelijk"; "I'm bored" -> "Ik verveel me" ("Ik ben saai" = I'm boring).
3. **Verb-final subclauses, separable verbs and fixed blocks.** Example: "...because I called him yesterday" -> "...omdat ik hem gisteren heb gebeld"; "Call me tomorrow" -> "Bel me morgen op". If an English sentence spans two blocks, a literal clause pushes the verb into the next block. Prevention: make each block a complete clause (use "want" + main-clause order instead of "omdat", or two short main clauses); never leave the final verb or separable particle for the next block.
4. **Modal particles.** Cause: English attitude via intonation and "just/come on/really". Dutch uses even, maar, wel, toch, hoor, gewoon, nou, eens/'s. Example: "Just try it" -> "Probeer het gewoon even"; "Come on, tell me" -> "Vertel nou"; "It's fine, really" -> "Het is echt prima hoor". Prevention: one particle where the attitude needs it; none stacked.
5. **Diminutives carry tone.** Cause: English "little/quick/bit" or nothing at all; Dutch softens with -je/-tje/-pje. Example: "a quick coffee" -> "even een bakje koffie"; "one sec" -> "momentje"; "video" -> "filmpje/video" (both common). Prevention: use diminutives for casual friendliness; do not add them to serious or angry lines (they sound belittling).
6. **Answering negative questions.** Example: "You don't like it?" - "Yes, I do!" -> "Vind je het niet leuk?" - "Jawel!" (plain "Ja" is ambiguous). Prevention: check every yes/no reply to a negative question.
7. **Spoken past.** Single completed events in speech take the perfect: "I saw it yesterday" -> "Ik heb het gisteren gezien". Simple past for states and narration chains ("Ik was moe", "Ik had geen tijd"). Choose the right auxiliary: zijn for movement/change ("Ik ben gevallen", "Ik ben naar huis gegaan"), hebben otherwise.
8. **Er and R-pronouns.** English "it/there" after prepositions becomes er/daar + preposition, often split: "I don't want to talk about it" -> "Ik wil er niet over praten" (not "over het"); "There are three" -> "Er zijn er drie". Missing "er" is a typical machine error.
9. **False friends.** eventually -> "uiteindelijk" (eventueel = possibly); actually -> "eigenlijk / echt" (actueel = current); brave -> "dapper" (braaf = well-behaved); sensible -> "verstandig" (sensibel = sensitive); slim (thin) -> "dun/slank" (slim = smart); argument (fight) -> "ruzie"; college -> "universiteit/hogeschool" (college = lecture); chef (cook) -> "kok" (chef = boss); kind -> "aardig/lief" (kind = child); to become -> "worden" (bekomen = recover).
10. **Anglicisms and the "Engelse ziekte" (split compounds).** Dutch writes compounds as one word: "make-uptas", "kerstdiner", "YouTubekanaal" style, never "kerst diner" (spelling of compounds with brand names: confidence: medium, check Woordenlijst). Calques: "That makes sense" -> "Dat klopt / Dat is logisch" ("Dat maakt sense" is youth slang only); "I'm excited" -> "Ik heb er zin in / Ik ben benieuwd" ("geëxciteerd" sounds odd or sexual). Netflix Dutch: avoid Anglicisms but keep established English words.
11. **English verbs inside Dutch.** Common YouTube loans are conjugated as Dutch weak verbs: liken -> "geliket", cancelen -> "gecanceld", daten -> "gedatet", chillen -> "gechilld" (confidence: medium, verify each in the Woordenlijst). Never leave English inflection ("ik heb gelikete", "ik heb cancelled").
12. **Clock times.** Dutch "half drie" = 2:30, not 3:30. Example: "at two thirty" -> "om half drie" or "om 14.30 uur". Prevention: in spoken lines prefer digits when the English gives digits; never translate "half past two" as "half twee" (= 1:30).
13. **Possessive and plural apostrophes on names and loans.** Names ending in a, i, o, u, y take 's: "Minji's vriendin", "Jimmy's video"; other names add s without apostrophe: "Jins hond"; names ending in s/x/z take only ': "Thomas' kamer". Plurals of loans ending in those vowels: "oppa's", "k-drama's". Keep Korean names exactly as in SOURCE_EN/glossary (no Dutch re-spelling such as "oe" for u).
14. **Length.** Dutch usually runs longer than English (confidence: low, industry estimate). Use colloquial short forms ("m'n", "'t", "'s", "da's" only in very casual lines), drop fillers, prefer "want" over "omdat" clauses.

## 5. Idiom, humor, slang, profanity
- Translate the function: "piece of cake" -> "een eitje"; "break a leg" -> "succes!"/"zet 'm op"; "not my cup of tea" -> "niet mijn ding". Puns: Dutch pun only if the specialist offers one; otherwise keep the point and flag.
- Common YouTube slang accepted in NL: "random", "awkward", "cringe", "vibe", "chill", "nice", "sorry", "fan", "date", "crush", "relaxed"; Dutch: "gezellig" (warm/cozy-fun, no English equivalent; use for "fun hangout"), "vet" (cool), "chill". Straattaal ("wollah", "mattie", "bro", "fissa") only if the speaker clearly speaks that way.
- Profanity, matched in intensity (Netflix: never censor, match severity): "damn" -> "verdorie / verdomme"; "shit" -> "shit" (fully naturalized); "fuck" -> "fuck / kut"; "what the fuck" -> "wat de fuck" (common) or "wat krijgen we nou"; "fucking" (intensifier) -> "kut-" ("kutdag") or "fucking"; "asshole" -> "klootzak / eikel". Dutch disease curses (kanker, tyfus, tering, klere) are much harsher than any English word and hurt people: never use them unless the pack explicitly requires matching such a curse. "Godverdomme" is strong and offends religious viewers; use for "goddamn" only at full intensity.

## 6. Sensitive terminology
- Migration background: "allochtoon/autochtoon" dropped by CBS (2016) -> "met een migratieachtergrond"; "westers/niet-westers" dropped by CBS (2021). "neger" and "negerzoen" offensive -> "zwarte mensen / zwart"; "Zwarte Piet" is politically loaded: flag, never decide. "race" -> "afkomst / huidskleur" ("ras" for humans is loaded).
- Identity: "lesbisch", "homo" (self-designation fine, schoolyard insult when used as one), "bi", "queer", "transgender persoon / trans vrouw / trans man", "non-binair". "travestiet" and "transseksueel" are outdated for identity. "uit de kast komen" = come out; "geout worden" = being outed: keep the distinction.
- Health: "zelfdoding / suïcide" preferred over "zelfmoord" in careful usage (confidence: medium); "mensen met een beperking" over "gehandicapten"; "mongool", "kankerlijer" as insults are highly offensive.
- Religion: "God" capitalized; jokes using "Allah", "Jezus" as exclamations: flag to the specialist.

## 7. Typography and numbers
- Two speakers: hyphen without a space, each line: "-Ga je mee?" / "-Tuurlijk." (Netflix Dutch).
- No semicolons and no exclamation marks in subtitles (Netflix Dutch). Carry intensity with wording and particles ("Echt niet, hoor", "Wauw") instead of "!". No space before ? or :. After a colon, lowercase unless a quote follows.
- Quotes: single ‘…’ without inner spaces; double "…" for quotes inside quotes (Netflix Dutch; general Dutch usage allows either if consistent).
- Ellipsis: one character … (U+2026), no spaces at a split point. No italics for emphasis; song titles in quotes, film/game/album titles in italics.
- Numbers: one to ten written out ("drie"), 11 and above in digits; round tens written out unless with a unit ("dertig", but "30 km"); sentence-initial number written out (Netflix). Decimal comma ("1,5"); thousands with a point ("10.000") in everyday text, space in technical text (Taaladvies). Currency: "€ 5" or "5 euro" (sign before the number with space, confidence: medium); "50.000 won". Time "14.30 uur" or "14:30" (confidence: medium). Dates "8 november 2026", "8-11-2026". Percent "50%" or "50 procent" (confidence: medium). Metric units.
- Diacritics: trema and accents are spelling, not decoration: "geëxciteerd", "ruïne", "één" (stressed "one", distinguishes from article "een"), "zeeën". Capital IJ at sentence start: "IJsland", "IJs" (both letters capital).
- Acronyms without periods (BBC, USA). Abbreviation of "meneer/mevrouw" only when the original is English (Netflix).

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
    - break at a logical point; prefer bottom-heavy pyramid (shorter top line)
    - break after punctuation or before conjunctions (en, maar, want, omdat, dat) or prepositions
    - never separate article/adjective from noun, first name from surname, number from unit, or a separable verb's particle from its clause when avoidable
    - never split a compound word across lines
    - never more than one speaker per line; second speaker marked with hyphen without space
    - one line if it fits in 42 characters
  source: https://partnerhelp.netflixstudios.com/hc/en-us/articles/215350158-Dutch-Timed-Text-Style-Guide (durations: https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements)
  confidence: high
```

## 9. YouTube
- Expected YouTube Studio entry: "Dutch" (nl). Studio may also list regional variants such as Dutch (Netherlands) / Dutch (Belgium); use plain "Dutch" (nl). Korean UI label expected "네덜란드어". Neither the exact Studio labels nor the Korean UI label could be verified from a YouTube source (confidence: low). File encoding UTF-8.

## 10. Quality red flags
- "mijn vriend/vriendin" for a platonic friend; u to viewers or je/u switching within a pair; stressed "jij/mijn" everywhere instead of "je/m'n"; "Ik ben koud/saai" for cold/bored; missing "er"; English word order with the verb not final in subclauses; split compounds ("kerst diner"); false friends (eventueel, actueel, braaf); "Ja" instead of "Jawel"; "half drie" mistranslated; English-inflected loan verbs; disease curses added; "allochtoon"; exclamation marks or semicolons; three dots instead of …; spaced speaker hyphen; Flemish words (gij, goesting).
- Back-checker and specialist must double-check: friend/partner wording against the intent file, address consistency, profanity intensity, clock times, and that no verb or particle moved to the neighboring block.

## 11. Default decisions for the language-specialist
- Address: jullie/je to viewers; je for peers, family, partners, close seniors; u for strangers, officials, professionals and marked distant deference.
- Unknown sex of referent: neutral noun (partner, collega, iemand, die persoon); known non-binary: "die".
- Platonic friend: "een vriend/vriendin van me"; romantic: "mijn vriend/vriendin".
- Tense: perfect for completed events in speech; simple past for zijn/hebben states.
- English loanwords: keep if established in NL YouTube speech; otherwise Dutch.
- Exclamations: no "!", intensity via words. Profanity: match English intensity, no disease curses by default.

## 12. Confidence and limits
- Subtitle limits, speaker dash, quotes, ellipsis, number spelling, no "!" and ";" rules: Netflix Dutch guide (high). Durations: Netflix general requirements (high).
- Medium: how widely je is used with grandparents/teachers/doctors in NL; currency, time and percent formats; brand-name compound spelling; loan-verb participles (geliket, gecanceld, gedatet, gechilld); zelfdoding vs zelfmoord preference.
- Low: Dutch text expansion rate; YouTube Studio labels (English and Korean UI).
- Slang currency (cringe, straattaal) and profanity mapping benefit from native review; not required before first use.
