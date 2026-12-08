---
language: Punjabi
language_ko: 펀자브어
language_code: pa
profile_file: punjabi (펀자브어).md
rank_tier: 3 (rank 37)
created: 2026-11-08
sources:
  - https://support.google.com/youtube/answer/6373554?hl=en (YouTube Help: automatic-captions list includes "Punjabi")
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/115003196707 (Netflix Hindi guide, closest Indic analogue: 42 chars, 2 lines, 22 CPS adult / 18 children, hyphen for dual speakers, U+2026 ellipsis, number style, no currency symbols)
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements (Netflix general: durations)
  - https://w3c.github.io/iip/guru/ (W3C Gurmukhi layout: mostly Western punctuation, danda for sentence end, ASCII digits common, words separated by spaces, nukta on 5 letters, tippi/bindi)
  - https://r12a.github.io/scripts/guru/pa.html (Punjabi orthography notes: break at spaces, closing marks incl. । must not start a line, “ ” and ‘ ’ quotes, tippi vs bindi contexts, addak, nukta storage order, three spacing vowel signs)
  - https://en.wikipedia.org/wiki/Punjabi_grammar (2 genders, ਤੂੰ/ਤੁਸੀਂ T-V with plural polite form, ergative ਨੇ in transitive perfective with object agreement, ਨੂੰ/ਦਾ/ਤੋਂ/ਵਿੱਚ, genitive agrees with possessed noun, copula ਹੈ/ਸੀ, -ਗਾ future, light verbs ਜਾਣਾ/ਲੈਣਾ/ਦੇਣਾ)
  - https://www.sikhiwiki.org/index.php/Gurmukhi (danda as traditional full stop; English punctuation added later)
overall_confidence: medium
native_review_recommended: true
native_reviewed: false
---

# Punjabi (펀자브어): English -> Punjabi translation profile

## 1. Target variety and audience
- Standard Eastern Punjabi (Indian Punjab written standard, Majhi-based) in **Gurmukhi only** (language-config). Never Shahmukhi (Arabic-script Pakistani Punjabi), never Devanagari, never Romanized Punjabi.
- Avoid marked Doabi/Malwai/Puadhi forms (ਬਾਈ as "bro", ਆ for ਹੈ) unless the context pack marks a rural or regional voice (item 11).
- YouTube Punjabi is everyday urban speech with English loans written in Gurmukhi (ਵੀਡੀਓ, ਚੈਨਲ, ਫ਼ੋਨ, ਸਬਸਕ੍ਰਾਈਬ). Use Sanskritized/Persianized formal words only for a formal English source.
- Audience: Indian Punjab, Delhi/Haryana, and a large diaspora (Canada, UK, US, Australia). Pakistani Punjabis mostly read Shahmukhi/Urdu and will not be reached by this file. Most viewers also know Hindi, so Hindi leakage is the main risk (item 6).

## 2. Register and address
- Three levels of "you": ਤੂੰ (intimate, peers, younger people, also God in prayer), ਤੁਸੀਂ (polite singular and all plurals; plural verb), ਆਪ (very formal/ceremonial, rare in speech).
- Creator to viewers: ਤੁਸੀਂ with plural verbs, plus vocatives such as ਦੋਸਤੋ ("friends"). 
- Imperatives carry the level: ਤੂੰ ਕਰ / ਬੈਠ; ਤੁਸੀਂ ਕਰੋ / ਬੈਠੋ. Polite deferred requests use **-ਇਓ** or a ਦੇਣਾ compound: "Don't forget to subscribe" -> ਸਬਸਕ੍ਰਾਈਬ ਕਰਨਾ ਨਾ ਭੁੱਲਿਓ; "Take care" -> ਆਪਣਾ ਖ਼ਿਆਲ ਰੱਖਿਓ (confidence: medium). A bare ਕਰ to viewers sounds rude.
- **ਜੀ** is the main respect marker: after names and kin terms (ਮੰਮੀ ਜੀ, ਭਾਜੀ), as polite "yes" (ਹਾਂ ਜੀ), and as a softener (ਜੀ ਬਿਲਕੁਲ). English "sir/ma'am/please" often maps to ਜੀ rather than a word for "please".
- Mapping the pack's relationship cues:
  - Elders, teachers, in-laws, strangers -> ਤੁਸੀਂ; third person in the honorific plural: "Dad came" -> ਪਾਪਾ ਜੀ ਆਏ (not ਆਇਆ, which is rude unless the pack marks affectionate banter).
  - Friends, siblings, partner, younger people -> ਤੂੰ. Vocatives: ਯਾਰ, ਵੀਰ / ਵੀਰੇ ("bro"), ਭੈਣੇ ("sis"), ਓਏ (very blunt, close friends only).
- Keep one level per speaker-listener pair; switch only for anger, mock-respect or a relationship change the pack shows.

## 3. Pronouns, gender and number
- Two genders. Inanimate nouns have gender: ਵੀਡੀਓ m., ਗੱਲ f., ਕਿਤਾਬ f., ਘਰ m. Loanword genders: confidence: medium.
- **Speaker gender is marked almost everywhere**: habitual present ਮੈਂ ਜਾਂਦਾ / ਜਾਂਦੀ ਹਾਂ; progressive ਕਰ ਰਿਹਾ / ਰਹੀ ਹਾਂ; future ਜਾਵਾਂਗਾ / ਜਾਵਾਂਗੀ; intransitive past ਮੈਂ ਗਿਆ / ਗਈ; adjectives ਥੱਕਿਆ / ਥੱਕੀ.
- Gender-free options when the pack gives none (and flag on the question list): subjunctive (ਮੈਂ ਜਾਵਾਂ?), dative constructions (ਮੈਨੂੰ ਡਰ ਲੱਗਿਆ "I got scared"), transitive perfective, where the verb agrees with the object (ਮੈਂ ਵੀਡੀਓ ਦੇਖਿਆ).
- Third-person pronouns are gender-free (ਉਹ / ਇਹ "he/she/it/they"); gender shows on the verb: ਉਹ ਆਇਆ / ਆਈ.
- Singular "they" for an unknown person: ਉਹ + plural verb (ਉਹ ਆਏ), which reads as neutral-respectful. For a known non-binary person there is no settled form: ask the specialist (confidence: low).
- Only one "we" (ਅਸੀਂ); no inclusive/exclusive split. Subjects drop freely in speech ("ਚੱਲੋ, ਚੱਲੀਏ" "let's go").

## 4. English -> Punjabi contrasts (core)
1. **ਤੂੰ/ਤੁਸੀਂ and verb agreement.** "Don't worry" -> ਫ਼ਿਕਰ ਨਾ ਕਰ (ਤੂੰ) / ਫ਼ਿਕਰ ਨਾ ਕਰੋ (ਤੁਸੀਂ). "Are you OK?" -> ਤੂੰ ਠੀਕ ਹੈਂ? / ਤੁਸੀਂ ਠੀਕ ਹੋ?. Prevention: fix the level per pair; ਤੁਸੀਂ always takes ਹੋ/-ਓ forms.
2. **Ergative without ਨੇ on 1st/2nd person.** In the transitive perfective, ਮੈਂ, ਅਸੀਂ, ਤੂੰ, ਤੁਸੀਂ take **no** ਨੇ; 3rd person does: ਉਸ ਨੇ, ਉਨ੍ਹਾਂ ਨੇ. The verb agrees with the object: "I watched the film" -> ਮੈਂ ਫ਼ਿਲਮ ਦੇਖੀ (f.); "She made tea" -> ਉਸ ਨੇ ਚਾਹ ਬਣਾਈ. Errors to catch: ਮੈਂਨੇ / ਮੈਨੇ (Hindi मैंने), ਮੈਂ ਫ਼ਿਲਮ ਦੇਖਿਆ.
3. **Speaker gender in every tense** (section 3). "I'll be honest" -> ਮੈਂ ਸੱਚ ਦੱਸਾਂਗਾ / ਦੱਸਾਂਗੀ. Prevention: take gender from the pack; if absent, use ਸੱਚ ਦੱਸਾਂ ਤਾਂ ("if I tell the truth") or a dative construction, and flag.
4. **Genitive agrees with the possessed noun**, in gender, number and case: ਮੇਰਾ ਭਰਾ, ਮੇਰੀ ਭੈਣ, ਮੇਰੇ ਦੋਸਤ, ਮੇਰੀਆਂ ਗੱਲਾਂ; "your channel" -> ਤੁਹਾਡਾ ਚੈਨਲ; honorific: ਮੇਰੇ ਪਾਪਾ. Prevention: check every ਦਾ/ਦੇ/ਦੀ/ਦੀਆਂ against the possessed noun, never the owner.
5. **Dative experiencer, obligation, possession.** "I like it" -> ਮੈਨੂੰ ਪਸੰਦ ਹੈ / ਮੈਨੂੰ ਚੰਗਾ ਲੱਗਦਾ; "I don't know" -> ਮੈਨੂੰ ਨਹੀਂ ਪਤਾ; "I have to go" -> ਮੈਨੂੰ ਜਾਣਾ ਪੈਣਾ / ਮੈਂ ਜਾਣਾ ਹੈ; "I have a car" -> ਮੇਰੇ ਕੋਲ ਕਾਰ ਹੈ; "I have a sister" -> ਮੇਰੀ ਇੱਕ ਭੈਣ ਹੈ. Never ਮੈਂ ਪਸੰਦ ਕਰਦਾ ਹਾਂ as a default "I like" (stiff calque).
6. **Hindi interference.** Hindi function words and Hindi-spelled forms in Gurmukhi are the top AI error: को -> ਨੂੰ; से -> ਤੋਂ / ਨਾਲ; में -> ਵਿੱਚ; का -> ਦਾ; था/थी -> ਸੀ (all persons, all genders); क्या -> ਕੀ; क्यों -> ਕਿਉਂ; कैसे -> ਕਿਵੇਂ; यहाँ -> ਇੱਥੇ; अभी -> ਹੁਣੇ; लेकिन -> ਪਰ; रहा है -> ਰਿਹਾ ਹੈ. Prevention: any Devanagari letter (U+0900-097F) is an error **except the danda । U+0964 and ॥ U+0965**, which Gurmukhi uses.
7. **Oblique case before postpositions.** ਮੁੰਡਾ -> ਮੁੰਡੇ ਨੂੰ; ਕਮਰਾ -> ਕਮਰੇ ਵਿੱਚ; ਬੱਚਿਆਂ ਨਾਲ ("with the kids"). ਨੂੰ also marks definite/human objects: "Call Mom" -> ਮੰਮੀ ਨੂੰ ਫ਼ੋਨ ਕਰੋ. Prevention: check the noun ending before every postposition.
8. **Particles carry English stress and tags.** ਹੀ / ਈ = "only/exactly" ("*I* did it" -> ਮੈਂ ਹੀ ਕੀਤਾ); ਵੀ = "also/even"; ਤਾਂ = topic/contrast (ਮੈਂ ਤਾਂ ਗਿਆ ਹੀ ਨਹੀਂ "Me, I didn't even go"); ਨਾ? = "right?" (ਸਹੀ ਹੈ ਨਾ?). Keep them when cutting for CPS.
9. **Compound verbs for completion or suddenness.** "I got tired" -> ਥੱਕ ਗਿਆ; "Just eat it" -> ਖਾ ਲੈ; "Tell me" -> ਦੱਸ ਦੇ / ਦੱਸ ਦਿਓ. Bare verbs sound flat or blunt.
10. **Kinship English leaves vague.** "uncle": ਚਾਚਾ (father's younger brother), ਤਾਇਆ (father's elder brother), ਮਾਮਾ (mother's brother), ਫੁੱਫੜ / ਮਾਸੜ (by marriage). "aunt": ਭੂਆ (father's sister), ਮਾਸੀ (mother's sister), ਚਾਚੀ, ਤਾਈ, ਮਾਮੀ. "brother-in-law": ਜੀਜਾ (sister's husband), ਸਾਲਾ (wife's brother; **also a common swear word**, so prefer ਘਰਵਾਲੀ ਦਾ ਭਰਾ if ambiguity is possible), ਦਿਓਰ / ਜੇਠ (husband's younger/elder brother). "cousin": ਕਜ਼ਨ or ਚਚੇਰਾ / ਮਮੇਰਾ ਭਰਾ. Prevention: lineage from the pack; if unknown, use ਕਜ਼ਨ / the generic word and flag.
11. **Spoken copula forms vs written.** Speech says ਕੀ ਹਾਲ ਆ? (ਆ = ਹੈ) and ਉਹ ਆਏ ਨੇ (ਨੇ = ਹਨ "are"). Default subtitles use ਹੈ / ਹਨ; never confuse plural copula ਨੇ with ergative ਨੇ (confidence: medium on how casual YouTube subtitles may go).
12. **Large numbers: ਲੱਖ / ਕਰੋੜ.** "a million views" -> 10 ਲੱਖ ਵਿਊਜ਼; "2 billion" -> 200 ਕਰੋੜ. Recount the zeros (confidence: medium on whether audiences prefer ਮਿਲੀਅਨ).
13. **Loanword spelling: nukta, addak, tippi/bindi.** English f, z, sh -> ਫ਼, ਜ਼, ਸ਼ (ਫ਼ੋਨ, ਜ਼ੀਰੋ, ਸ਼ੋਅ). Gemination uses addak ੱ (ਗੱਲ, ਸੱਚ), never a doubled consonant. Nasal: tippi ੰ after short vowels (ਮੁੰਡਾ), bindi ਂ after long vowels (ਨਹੀਂ, ਮੈਂ). Store nukta right after the consonant (base + ਼, not precomposed). Prevention: one spelling per word per file (ਵੀਡੀਓ, not ਵੀਡਿਓ and ਵੀਡੀਓ mixed).
14. **Proper nouns and calques.** Transliterate names consistently (ਸਿਓਲ "Seoul"). Avoid: "That makes sense" -> ਗੱਲ ਸਮਝ ਆਉਂਦੀ ਹੈ (not ਇਹ ਅਰਥ ਬਣਾਉਂਦਾ ਹੈ); "literally" as an intensifier -> ਸੱਚੀਂ (not ਸ਼ਾਬਦਿਕ ਤੌਰ 'ਤੇ); "Have a good day" -> ਤੁਹਾਡਾ ਦਿਨ ਵਧੀਆ ਲੰਘੇ. Western references stay; add no explanations.

## 5. Idiom, humor, slang, profanity
- Translate idioms by sense; use a Punjabi ਅਖਾਣ only if the tone matches ("piece of cake" -> ਖੱਬੇ ਹੱਥ ਦੀ ਖੇਡ / ਬਹੁਤ ਸੌਖਾ; confidence: medium).
- Casual words: ਵਧੀਆ ("great"), ਸਿਰਾ / ਘੈਂਟ ("awesome", youth slang), ਕਮਲਾ / ਕਮਲੀ ("silly, crazy", affectionate), ਬੱਲੇ ਬੱਲੇ ("hurray"), ਯਾਰ. Slang strength and regional spread: confidence: low.
- Profanity: same severity, never add any. Mild: ਹਾਏ ਰੱਬਾ, ਓ ਤੇਰੀ, ਧੱਤ ਤੇਰੇ ਦੀ. Insults: ਗਧਾ, ਬੇਵਕੂਫ਼, ਪਾਗਲ; ਸਾਲਾ is a mid-strength curse. Mother/sister abuse words are far stronger than casual English "fuck": use them only for a targeted insult of that strength and flag (confidence: low).
- Keep in Gurmukhi script: OMG -> ਓ ਮਾਈ ਗੌਡ, cringe -> ਕ੍ਰਿੰਜ, vlog -> ਵਲੌਗ, brand and platform names.

## 6. Sensitive terminology (flag, never decide publication)
- Religion: greetings are faith-coded: ਸਤ ਸ੍ਰੀ ਅਕਾਲ (Sikh, widely used generally in Punjab), ਨਮਸਤੇ (Hindu), ਅੱਸਲਾਮੂ ਅਲੈਕੁਮ (Muslim). For English "hi/hello", default ਹੈਲੋ unless the pack shows the speaker's own greeting. "Oh my God" -> ਹਾਏ ਰੱਬਾ (cross-community) rather than ਵਾਹਿਗੁਰੂ (Sikh-specific). Never joke-ify Sikh articles (ਪੱਗ/ਦਸਤਾਰ, ਕੇਸ); "Sardarji jokes" are offensive.
- Politics: 1947 Partition, 1984 (Operation Blue Star, anti-Sikh riots), Khalistan, the 2020-21 farmers' protest, drug addiction in Punjab. Keep the English's wording; never add loaded terms (ਅੱਤਵਾਦੀ "terrorist" vs ਖਾੜਕੂ "militant" is politically charged).
- Caste: never add caste words; caste slurs (e.g. ਚੂਹੜਾ) are never introduced. "Jatt" pride is a frequent pop-culture theme: keep only if in the English.
- Gender/sexuality: ਸਮਲਿੰਗੀ, ਗੇ, ਲੈਸਬੀਅਨ, ਟਰਾਂਸਜੈਂਡਰ; ਕਿੰਨਰ is the respectful word; ਖੁਸਰਾ (often derogatory) and ਛੱਕਾ (slur) are never introduced.
- Disability: ਦਿਵਿਆਂਗ (government term) vs ਅਪਾਹਜ (blunt, older). Follow the speaker; flag (confidence: low).

## 7. Typography and numbers
- Sentence end: **danda । (U+0964)** by default, following the traditional and newspaper norm (W3C/r12a: danda for sentence end; Western period less common in Punjabi). Never mix । and "." for sentence ends in one file (confidence: medium). ? ! , are Western, with no space before them; no space before । either.
- Ellipsis … (U+2026), no three dots; mid-sentence continuation "…ਤਾਂ" with no space (Netflix Indic).
- Dual speakers: hyphen without a space, one speaker per line ("-ਕਿੱਥੇ ਚੱਲਿਆ?" / "-ਘਰ।") by analogy with Netflix Hindi (confidence: medium).
- Quotes: “ ” outside, ‘ ’ inside (r12a). Titles in quotes, no italics.
- Digits: Western 0-9 (W3C: modern text tends to use ASCII digits); never mix with ੦-੯ (confidence: medium).
- Number style (Netflix Indic): spell out 1-10, numerals from 11; decimal point 16.8; time 8:30; no currency symbols: 10 ਡਾਲਰ, 500 ਰੁਪਏ; % -> ਫ਼ੀਸਦੀ (confidence: medium).
- Dates: 8 ਨਵੰਬਰ 2026 (confidence: medium).
- Script: no capitals; break only at spaces; never start a line with a vowel sign, addak, tippi/bindi, nukta, । or closing punctuation; never end a line with an opening quote/bracket (r12a). Keep conjuncts with subjoined ੍ਰ ੍ਹ ੍ਵ intact (ਪ੍ਰੇਮ, ਉਨ੍ਹਾਂ). ਿ (sihari) is typed after its consonant though shown before it: never "fix" the order.

## 8. Subtitle limits
```yaml
subtitle_limits:
  max_lines: 2
  max_chars_per_line: 42
  max_cps: 22
  counting: characters
  count_spaces: true
  count_punctuation: true
  min_duration_sec: 0.833
  max_duration_sec: 7
  direction: ltr
  no_space_script: false
  line_break_rules:
    - one line when it fits; if two lines, bottom-heavy, never only one or two words on the top line
    - break after punctuation or before conjunctions (ਅਤੇ, ਪਰ, ਕਿਉਂਕਿ, ਤਾਂ, ਜੋ, ਕਿ)
    - break only at spaces; never before । or closing punctuation, never after an opening quote
    - never separate a noun from its postposition (ਮੁੰਡੇ ਨੂੰ, ਘਰ ਵਿੱਚ, ਮੇਰੇ ਕੋਲ)
    - never separate a verb from its auxiliary, light verb or negation (ਕਰ ਰਿਹਾ ਹਾਂ, ਥੱਕ ਗਿਆ, ਨਾ ਕਰੋ, ਨਹੀਂ ਪਤਾ)
    - never separate a number from its unit or currency word (10 ਡਾਲਰ, 5 ਲੱਖ)
    - dual speakers: hyphen without space at the start of each line, one speaker per line
  source: estimated from the Netflix Hindi guide (no Netflix Punjabi guide found) https://partnerhelp.netflixstudios.com/hc/en-us/articles/115003196707 ; durations https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements
  confidence: low
```
- **How characters are counted** (`multilang_check.py`, counting: characters): Unicode code points, **skipping combining marks Mn/Me**; spaces and punctuation count. For Gurmukhi:
  - Count: consonants, independent vowels (ਅ ਆ ਇ ਈ ਉ ਊ ਏ ਐ ਓ ਔ), the three spacing vowel signs (Mc) ਾ ਿ ੀ, visarga ਃ, digits, punctuation including ।.
  - Do not count (Mn): ੁ ੂ ੇ ੈ ੋ ੌ, tippi ੰ, bindi ਂ, addak ੱ, nukta ਼, virama ੍.
  - Examples: "ਮੈਨੂੰ ਪਤਾ ਹੈ" = 8; "ਨਹੀਂ" = 3; "ਗੱਲ" = 2; "ਵੀਡੀਓ" = 5; "ਸਬਸਕ੍ਰਾਈਬ" = 8.
  - Because many Gurmukhi vowels and all nasal/gemination marks are free, 42 per line is somewhat lenient on screen (confidence: low; native review should check that 42 such characters fit).
- Children's content: 18 CPS (Netflix Hindi analogue), only if the pack marks a kids' audience.

## 9. YouTube
- Subtitle language: "Punjabi", code pa (language-config; ISO 639-1). YouTube Help lists "Punjabi" among automatic-caption languages. The exact YouTube Studio menu string (it may appear as "Punjabi" or with a script qualifier) and the Korean UI label (펀자브어) were not verified.
- Caveat: the file is Gurmukhi; Shahmukhi readers (Pakistan) are not served by it. If YouTube Studio offers a Gurmukhi-specific variant (e.g. pa-Guru), prefer it; otherwise use plain pa (confidence: low).
- Encoding: UTF-8. Keep nukta letters decomposed (base + ਼) as typed.

## 10. Quality red flags
- Devanagari letters or Hindi grammar (ਮੈਂਨੇ, ਥਾ, ਕਯਾ, को/से/में) in Punjabi text; Shahmukhi or Latin script. Do not flag । ॥.
- ਤੂੰ/ਤੁਸੀਂ mixed for one pair; bare imperatives to viewers; ਪਾਪਾ ਆਇਆ for a respected elder.
- ਨੇ attached to ਮੈਂ/ਅਸੀਂ/ਤੁਸੀਂ; perfective verb agreeing with the subject instead of the object; genitive agreeing with the owner (ਮੇਰਾ ਭੈਣ); missing oblique (ਮੁੰਡਾ ਨੂੰ).
- Wrong or guessed speaker gender in future/habitual/progressive forms.
- Calques: ਇਹ ਅਰਥ ਬਣਾਉਂਦਾ ਹੈ, ਸ਼ਾਬਦਿਕ ਤੌਰ 'ਤੇ as intensifier, ਮੈਂ ਪਸੰਦ ਕਰਦਾ ਹਾਂ for every "I like".
- Mixed । and ".", three dots, space before ?/!, mixed digits, doubled consonants instead of addak, inconsistent loan spellings; million/billion not converted; ਸਾਲਾ misread; profanity escalated or erased.
- Back-checker and specialist must check: address level, ergative agreement, speaker gender, genitive and oblique forms, Hindi leakage, 42 x 2 / 22 CPS.

## 11. Default decisions for the language-specialist
- Viewers -> ਤੁਸੀਂ + ਦੋਸਤੋ; requests and sign-offs in -ਇਓ / ਦਿਓ. Friends, partner, younger people -> ਤੂੰ. Elders -> ਤੁਸੀਂ, honorific plural + ਜੀ in the third person.
- Unknown gender: subjunctive, dative or transitive-perfective construction; flag.
- Unknown kinship lineage: ਕਜ਼ਨ / generic word plus a flag; avoid ਸਾਲਾ if it could read as a curse.
- Greeting "hi/hello" -> ਹੈਲੋ unless the pack gives the speaker's own greeting.
- CPS cuts: drop fillers and repeated subjects first; choose the shorter of loanword/native word (ਟਾਈਮ / ਸਮਾਂ); keep ਹੀ, ਤਾਂ, ਨਾ? when they carry tone.

## 12. Confidence and limits
- No official Punjabi subtitle guide found. 42 chars / 2 lines / 22 CPS are estimated from the Netflix Hindi guide (confidence: low). Durations come from the Netflix general guide (confidence: high).
- Needs native review:
  - Whether 42 characters (Mn-excluded count) fit on one line.
  - Danda । vs period for sentence ends in YouTube subtitles.
  - The -ਇਓ polite request forms and the spoken copula (ਆ / ਨੇ) tolerance.
  - Western vs Gurmukhi digits; ਲੱਖ/ਕਰੋੜ vs ਮਿਲੀਅਨ.
  - Loanword genders and spellings.
  - Dual-speaker hyphen.
  - Slang (ਸਿਰਾ, ਘੈਂਟ) and the profanity scale.
  - Default greeting and disability term; non-binary forms.
  - YouTube Studio label/code variant and the Korean UI label.
