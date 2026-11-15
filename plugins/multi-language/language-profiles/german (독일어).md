---
language: German
language_ko: 독일어
language_code: de
profile_file: german (독일어).md
rank_tier: 1
created: 2026-11-08
sources:
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/217351587 (Netflix German Timed Text Style Guide: 42 chars/line, 2 lines, 17 CPS adult, hyphen without space for two speakers, numbers 1-12 spelled out, period thousands separator from 5 digits, currency after number, U+2026 ellipsis, Duden as reference, du/dir lowercase)
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements (min 5/6 s, max 7 s, general line-break rules)
  - https://www.berliner-zeitung.de/news/gender-stern-ist-nicht-teil-amtlicher-rechtschreibung-li.2234648 (gender star not part of official orthography)
  - https://www.berliner-zeitung.de/news/rat-fuer-deutsche-rechtschreibung-gender-binnenzeichen-nicht-kernbestand-der-orthografie-li.369478 (Rat fuer deutsche Rechtschreibung, 2023)
  - https://www.debian.org/international/german/rules (German quotation mark options „“ and »«)
  - https://www.schule-bw.de/themen-und-impulse/medienbildung/lernmaterial/zitierregeln/formate/pdf/rechtschreibung-in-zitaten.pdf (double „“ and single ‚‘ quotes)
overall_confidence: medium
native_review_recommended: false
native_reviewed: false
---

# German (독일어): English -> German translation profile

## 1. Target variety and audience
- Standard German as written in Germany (Bundesdeutsch), Latin script with ä ö ü ß, spelling per Duden / official orthography (Netflix German guide I.19, I.23).
- Audience: Germany (largest), Austria, Switzerland, plus German learners. Avoid Austrian-only (Jänner, Sackerl, Paradeiser) and Swiss-only forms (no ß, "Velo"); avoid regional slang (Berlin "wa", Bavarian "fei"). Use ß as in Germany ("groß", "weiß").

## 2. Register and address
- German YouTube convention: creators address viewers with informal plural "ihr" ("Hey Leute, wie geht's euch?") and a single viewer with "du". Do not use "Sie" to the audience unless the context pack marks the creator's channel or the segment as formal (e.g. institutional statement).
- Inside the video: "du" for friends, family, partners, peers, children, gaming/online peers; "Sie" (+ Herr/Frau + surname) for strangers in service or official roles, doctors, teachers, older people the speaker defers to, first business contacts.
- Mapping from context-pack cues: honorific/deferential speech toward an elder or a superior -> Sie only if the relationship is distant or professional; deference inside a close relationship (older sibling, older close friend, senior colleague the speaker hangs out with) -> du (German has no "respectful du"; express respect with word choice, not with Sie). A switch from formal to informal in the source (e.g. "let's drop the formalities") -> mark it with the explicit German move "Wollen wir uns duzen?".
- Fix one form per speaker pair for the whole video and log it in the decision log.

## 3. Pronouns, gender and number
- German is not pro-drop: every finite verb needs an explicit subject ("Bin gleich da" is colloquial but acceptable only as clipped speech).
- Three grammatical genders; articles, adjectives and many nouns change for the referent's sex: der Lehrer / die Lehrerin, ein Freund / eine Freundin, mein Ex / meine Ex. English "friend, neighbor, coworker, boss, ex, partner, they" hides this. Resolve sex from intent and decision log; if unknown use a neutral rewrite ("eine Person", "jemand aus meiner Klasse", "mein Schwarm", "die Leute") and add it to the specialist's question list.
- "you" -> du / ihr / Sie (section 2). Generic "you" ("you never know") -> "man" ("Man weiß ja nie").
- Singular "they" (person of unknown or non-binary gender): no established pronoun. Repeat the name or use "die Person"; neopronouns (e.g. "dey", "xier") only if the pack states the person uses them.
- "sie" means she, they, and (capitalized) formal you. At sentence start "Sie" is ambiguous: rephrase if the line could be misread.

## 4. English -> German contrasts (core)
1. **"friend" vs "boyfriend/girlfriend" collapse.** Cause: "mein Freund / meine Freundin" normally means boyfriend/girlfriend. Example: "I went with my friend" -> "Ich war mit meiner Freundin da" (reads as "my girlfriend"). Prevention: for a non-romantic friend use "mit einer Freundin", "mit einem Kumpel", "mit 'ner Freundin von mir"; for a partner use "mein Freund / meine Freundin". Check the relationship in the intent file before every occurrence.
2. **du / ihr / Sie** (one English "you"). Example: "Did you guys eat?" -> "Habt ihr gegessen?"; to a doctor "Can you help me?" -> "Können Sie mir helfen?". Prevention: section 2; never mix within a pair.
3. **Spoken past = Perfekt, not Präteritum.** Cause: English simple past maps to German written Präteritum, which sounds like a novel in speech. Example: "I saw it yesterday" -> "Ich hab das gestern gesehen" (not "Ich sah es gestern"). Prevention: Perfekt for narrated events in speech; Präteritum only for sein, haben, modals ("war", "hatte", "musste", "wollte").
4. **No progressive or "going to" form.** Example: "I'm eating" -> "Ich esse gerade"; "I was about to call you" -> "Ich wollte dich gerade anrufen"; "I'm going to tell her" -> "Ich sag's ihr". Prevention: present tense + "gerade"/time adverb; never "Ich bin am Gehen zu…" calques.
5. **Verb position (V2 / verb-final) and fixed block structure.** Cause: subordinate clauses and separable verbs put key verbs at the end ("…, weil ich ihn gestern angerufen habe"; "Ruf mich morgen an"). When an English sentence runs across two blocks, a literal German clause pushes its verb into the next block, which moves content. Prevention: make each block a complete German clause where possible (main clause instead of "weil"-clause: "…, denn ich hab ihn angerufen" or two short main clauses); never leave a separable prefix or the final verb for the next block.
6. **Experiencer dative and "be" + adjective.** Example: "I'm cold" -> "Mir ist kalt" ("Ich bin kalt" = I am cold-hearted); "I'm hot" -> "Mir ist heiß" ("Ich bin heiß" = I'm sexy/aroused); "I'm bored" -> "Mir ist langweilig" ("Ich bin langweilig" = I'm boring); "I'm done" -> "Ich bin fertig" also means "I'm exhausted": check intent.
7. **Modal particles.** Cause: English carries attitude with intonation, tags and "just/come on/really"; German uses unstressed particles (ja, doch, halt, mal, eben, schon, eh). Example: "Just try it" -> "Probier's doch mal"; "Come on!" -> "Komm schon!"; "It is what it is" -> "Ist halt so". Prevention: add one particle where the English attitude needs it; do not stack them (CPS) and do not drop them all (sounds robotic).
8. **"Doch" after negative questions.** Example: "You don't like it?" - "Yes, I do!" -> "Magst du's nicht?" - "Doch!" ("Ja" would be confusing). Prevention: check every yes/no answer to a negative question.
9. **False friends.** "become" -> "werden" (bekommen = get); "actually" -> "eigentlich / tatsächlich" (aktuell = current); "eventually" -> "irgendwann / schließlich" (eventuell = maybe); "sensible" -> "vernünftig" (sensibel = sensitive); "gift" -> "Geschenk" (Gift = poison); "brave" -> "mutig" (brav = well-behaved); "chef" -> "Koch" (Chef = boss); "handy" -> "praktisch" (Handy = mobile phone); "kind" -> "nett" (Kind = child).
10. **Calques / Denglisch.** "I'm not sure" -> "Ich bin mir nicht sicher"; "I remember that" -> "Ich erinnere mich daran" (not "Ich erinnere das"); "in 2020" -> "2020" or "im Jahr 2020"; "at the end of the day" -> "letztendlich"; "Das macht Sinn" is now accepted and common, keep it. Accepted loanwords stay: "cool", "krass" (native), "Vlog", "Fans", "Date", "Crush" (young audience), "Coming-out", "Story" (Instagram).
11. **kein vs nicht.** Example: "I don't have time" -> "Ich hab keine Zeit" (not "nicht Zeit"); "That's not a problem" -> "Das ist kein Problem". Prevention: negate indefinite or bare nouns with "kein".
12. **Text expansion and long compounds.** German usually runs longer than English (industry estimates commonly 20-35%; confidence: low). Compounds ("Kindergeburtstagsfeier") cannot be hyphenated across lines. Prevention: shorter synonyms, colloquial contractions ("hab", "gibt's", "'ne"), "man" constructions, drop redundant fillers.
13. **Fillers.** "like" -> "so", "halt", "irgendwie" (never "wie" as filler); "you know" -> "weißt du" or tag "oder?"; "literally" -> "echt / wirklich / komplett" ("buchstäblich" sounds bookish); "oh my god" -> "Oh mein Gott" or "Krass!".
14. **Proper nouns and culture items.** Keep Korean names exactly as in SOURCE_EN / glossary (German readers may mispronounce "j", "eo", but do not re-spell). Genitive of names: "Minjis Freundin" (no apostrophe); names ending in s/ß/x/z take an apostrophe: "Max' Hund". Korean kinship/fandom terms (unnie, oppa, sunbae): follow the glossary; if kept, do not decline them or add German plural -s unless the glossary does. Convert imperial units to metric unless plot-relevant (Netflix I.13).

## 5. Idiom, humor, slang, profanity
- Idioms: translate the function ("piece of cake" -> "ein Kinderspiel"; "break a leg" -> "Hals- und Beinbruch"). Puns: German pun only if the specialist offers one; otherwise keep the point and flag.
- Slang for a general YouTube audience: "krass", "mega", "voll", "Alter" (to a male peer, also as interjection), "chillen", "cringe" (Youth word of the year 2021, widely used). Avoid dated or narrow youth slang ("Ehrenmann/Ehrenfrau" fine; "sheesh", "Digga" only if the speaker is clearly young and casual).
- Profanity, matched to English intensity: "damn" -> "Mist / verdammt"; "shit" -> "Scheiße"; "fuck" (exclamation) -> "Scheiße! / verdammte Scheiße"; "fucking" (intensifier) -> "verdammt / scheiß-" ("scheißegal"). German "Fick dich" is very strong; use only for "fuck you" said with real aggression. "Arschloch" = asshole.
- Keep as-is: brand and platform names, "OK/okay", "Sorry" (common in speech), "Vlog", "Livestream".

## 6. Sensitive terminology
- Gendering: gender characters (Stern, Doppelpunkt, Unterstrich: "Zuschauer*innen") are not part of official orthography per Rat für deutsche Rechtschreibung (sources above) and are politically contested. Default: neutral forms ("Leute", "alle", "ihr", "Fans", "Zuschauende") or pair forms; use gender characters only if the pack shows the creator wants them. Flag, never decide.
- Identity: "lesbisch", "schwul", "bi", "queer", "trans Frau / trans Mann", "nicht-binär"; "Transsexuelle(r)" and "Transvestit" are outdated; "homosexuell" is clinical. "come out" -> "sich outen / mein Coming-out"; "geoutet werden" means being outed by others: keep the distinction.
- "Rasse" for humans is heavily loaded (Nazi history): render "race" as "Herkunft", "Hautfarbe", "ethnische Zugehörigkeit". "Schwarze Menschen" (capital S, self-designation). "Zigeuner" is offensive -> "Sinti und Roma". The N-word and "Mohr" are offensive.
- Nazi-era vocabulary carries legal/social risk: avoid "Führer" for "leader" (use "Anführer/Chef/Leiter"), "Endlösung", "Sonderbehandlung", "Arbeit macht frei", "Sieg Heil" in jokes. Flag any Nazi reference to the specialist.
- Health: "Suizid / sich das Leben nehmen" preferred over "Selbstmord"; "Menschen mit Behinderung" (not "Behinderte"); "behindert" as an insult is offensive; "geisteskrank" is stigmatizing -> "psychisch krank".

## 7. Typography and numbers
- Two speakers in one block: each line starts with a hyphen WITHOUT a space: "-Kommst du mit?" / "-Klar!" (Netflix German I.7).
- Quotation marks: German „…“ and inner ‚…‘ (Duden standard). The Netflix German guide asks for double quotes / single quotes inside (glyph shape not verifiable in the fetched text; confidence: medium).
- Ellipsis: single character … (U+2026), no space mid-sentence. Dash for asides: en dash with spaces " – ".
- Capitalize all nouns and nominalized words ("das Beste", "beim Essen"); polite "Sie/Ihnen/Ihr" capitalized; "du/dir/dich/ihr/euch" lowercase (Netflix I.19).
- Numbers: 1-12 written out, above 12 digits; a sentence-initial number is written out (Netflix I.13). Decimal comma ("1,5"); period as thousands separator from 5 digits ("10.000", but "5000"). Time with colon: "14:30 Uhr". Dates: "8. November" / "08.11.2026". Ordinal = digit + period ("am 3. Tag").
- Currency after the number with a space: "300 $", "5 €", "50.000 Won". Units with a space: "6 km", "20 °C". Percent: "50 %" (space, Duden/DIN; confidence: medium).
- Keep umlauts and ß; never replace with ae/oe/ue/ss in Germany German.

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
    - keep grammatical and semantic units intact; break after punctuation, before conjunctions (und, aber, weil, dass) or before prepositions
    - never separate article/adjective from noun, first name from surname, verb from subject pronoun, reflexive pronoun or "nicht"
    - never hyphenate a compound word across lines
    - prefer a bottom-heavy pyramid (shorter top line) but not one or two words alone on top
    - one line if it fits in 42 characters
  source: https://partnerhelp.netflixstudios.com/hc/en-us/articles/217351587 (durations and break rules: https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements)
  confidence: high
```

## 9. YouTube
- Expected YouTube Studio entry: "German" (de). Studio may also offer regional entries such as German (Germany), (Austria), (Switzerland); use plain "German" (de) for this profile. Exact Studio labels and the Korean UI label (likely 독일어) were not verified from a YouTube source (confidence: low). File encoding UTF-8.

## 10. Quality red flags
- "meine Freundin"/"mein Freund" for a platonic friend; Sie to viewers or du/Sie switching within a pair; Präteritum in casual narration ("ich ging", "ich sagte"); "Ich bin kalt/heiß/langweilig"; "Ja" instead of "Doch"; false friends (bekommen, eventuell, aktuell, sensibel); English word order with the verb in the wrong place; missing modal particles (stiff) or stacked particles; Genderstern added without instruction; "Rasse" for "race"; lowercase nouns or capitalized "Du"; ae/oe/ue instead of umlauts; Swiss "ss" for ß; spaced two-speaker dash; three dots instead of …; overlong blocks from keeping every English filler.
- Back-checker and specialist must double-check: friend/partner wording against the intent file, address form consistency, profanity intensity, and that no verb or prefix moved into the neighboring block.

## 11. Default decisions for the language-specialist
- Address: ihr/du to viewers; du for peers, family, partners, close seniors; Sie for strangers, officials, professionals and marked distant deference.
- Unknown sex of referent: neutral rewrite; if impossible, masculine generic only for mixed or unknown groups, and record it.
- Platonic "friend": "eine Freundin / ein Freund von mir", "Kumpel"; romantic: "mein Freund / meine Freundin".
- Tense: Perfekt in speech; Präteritum for sein, haben, modals.
- Vocabulary: Germany German; neutral colloquial over regional slang.
- Fillers: drop when CPS requires; keep one particle when it carries attitude.
- Numbers, currency, quotes: section 7.

## 12. Confidence and limits
- Subtitle limits (42 / 2 lines / 17 CPS) and typography come directly from the Netflix German guide (high). Durations from Netflix general requirements (high).
- Quotation-mark glyph in the Netflix guide vs Duden „…“ (confidence: medium). Percent spacing (medium). Expansion rate 20-35% (low, industry estimate).
- YouTube Studio label/code and Korean UI label not verified (low).
- Slang currency ("cringe", "Digga", "sheesh") and profanity mapping benefit from native review; native review not required before first use.
