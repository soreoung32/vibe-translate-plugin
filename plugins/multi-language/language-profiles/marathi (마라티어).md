---
language: Marathi
language_ko: 마라티어
language_code: mr
profile_file: marathi (마라티어).md
rank_tier: 3 (rank 23)
created: 2026-11-08
sources:
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/4483518309907-Marathi-Timed-Text-Style-Guide (Netflix Marathi Timed Text Style Guide; fetched)
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements (Netflix general requirements: 5/6 s min, 7 s max)
  - https://support.google.com/youtube/answer/6373554?hl=en (YouTube Help: automatic captions list includes "Marathi"; native label मराठी)
  - https://en.wikipedia.org/wiki/Marathi_grammar (3 genders, tu/tumhi/aapan, inclusive/exclusive we, ergative -ne/-ni, suffixed cases, naka/nako)
  - https://en.wikipedia.org/wiki/Marathi_language (standard Marathi, Balbodh Devanagari, eyelash ra, anusvara in खरं, English loanwords)
  - https://community.icann.org/download/attachments/53776300/LGR-Proposal_Devanagari_20171011.pdf?api=v2 (Marathi uses ॲ U+0972 where Hindi uses ऍ)
  - https://www.theweek.in/news/india/2023/09/16/maharashtra-aurangabad-officially-renamed-chhatrapati-sambhajinagar-osmanabad-is-now-dharashiv.html (official city renaming)
overall_confidence: medium
native_review_recommended: true
native_reviewed: false
---

# Marathi (마라티어): English -> Marathi translation profile

## 1. Target variety and audience
- Modern Standard Marathi ("प्रमाण मराठी"; Netflix Marathi guide: no dialect words) in Balbodh Devanagari. Never Romanized Marathi, never Hindi.
- Spoken-YouTube register: everyday Pune/Mumbai standard with assimilated English loanwords in Devanagari (व्हिडिओ, चॅनल, फोन, शर्ट). Avoid heavy Sanskritized words (दूरध्वनी, चलचित्र) unless the English is formal; Netflix: transliterations must match the formality of the dialogue.
- Audience: Maharashtra (Mumbai, Pune, Nagpur, Marathwada), Goa, Belagavi region, diaspora (US, Gulf). Most are bilingual in Hindi and English, which is the main interference risk (section 4 item 9).

## 2. Register and address
- Three-way "you": तू (intimate/familiar), तुम्ही (polite or plural), आपण (very formal, ceremonial). In modern speech आपण is far more common as inclusive "we" than as "you".
- Creator to viewers: तुम्ही with plural verbs; vocative मित्रांनो ("friends") keeps warmth. आपण-as-you only if the context pack marks a formal announcement voice.
- Mapping relationship cues from the context pack:
  - Elders, parents-in-law, teachers, strangers, customers -> तुम्ही; imperative -आ (बसा "sit", या "come", सांगा "tell"). Vocative अहो.
  - Friends, peers, younger siblings, partner (most couples) -> तू; imperative bare stem (बस, ये, सांग). Vocatives अरे (to male), अगं (to female).
  - Honoured third persons (parents, elders) -> plural verbs: "Mom said" -> आई म्हणाल्या (respectful) vs आई म्हणाली (affectionate, very common for one's own mother). Follow the pack's intimacy cue.
- Switch level only when the pack shows anger, teasing mock-respect or a changed relationship. One level per speaker-listener pair.

## 3. Pronouns, gender and number
- Three genders: masculine, feminine, neuter. Inanimates have gender (फोन m., गाडी f., घर n.); adjectives in -आ, possessives (माझा/माझी/माझं) and many verbs agree.
- First-person verbs mark speaker gender in present and past: "I do" मी करतो/करते; "I went" मी गेलो/गेले. Second person singular too: तू गेलास/गेलीस. English never shows this.
- Gender-free escapes (use when the pack gives no gender, and flag): first-person future मी करीन/करेन (same for both); dative constructions मला वाटलं, मला जमलं; तुम्ही forms (तुम्ही गेलात).
- Pro-drop: subjects are routinely dropped (चल, जाऊया "let's go"); do not repeat मी/तुम्ही every line.
- English singular "they" (unknown person) -> ते with plural verb (masculine/honorific plural, reads neutral); for a known non-binary person, ask the specialist: no settled neutral form (confidence: low).
- Inclusive vs exclusive "we": see section 4 item 2.

## 4. English -> Marathi contrasts (core)
1. **तू/तुम्ही and the verb ending.** Cause: one English "you". Example: "Don't worry" -> काळजी करू नका (तुम्ही) / काळजी करू नकोस (तू). Prevention: fix the level per pair from the pack; never pair तुम्ही with नकोस or a bare-stem imperative.
2. **Inclusive आपण vs exclusive आम्ही.** Cause: English "we" is ambiguous. Example: "We all get tired sometimes" (speaker + viewers) -> आपण सगळेच कधीकधी थकतो; "We filmed this in Seoul" (the crew only) -> आम्ही हे सोलमध्ये शूट केलं. Prevention: decide whether the viewer is included from intent; आम्ही to viewers can sound like excluding them.
3. **Speaker gender on verbs.** Example: "I was so nervous" -> मी खूप घाबरलो होतो / घाबरले होते. Prevention: speaker profile in the pack; if absent use मला खूप भीती वाटत होती ("fear was felt by me") and flag.
4. **Ergative -ने/-नी, but not for मी/तू/आम्ही/तुम्ही.** Cause: Hindi-trained models write "मीने". Example: "She watched the movie" -> तिने चित्रपट पाहिला (verb masc., agreeing with चित्रपट); "I watched the series" -> मी मालिका पाहिली (no ने; verb fem. for मालिका); "you did it" -> तू केलंस (2sg -स). Prevention: ने only for third-person subjects; agree the verb with the object.
5. **Dative experiencers.** "I like / know / need / am hungry" -> मला आवडतं, मला माहीत आहे, मला हवं आहे, मला भूक लागली आहे. "I have a sister" -> मला एक बहीण आहे (kin); माझ्याकडे is for possessions (माझ्याकडे गाडी आहे). Prevention: never मी आवडतो for "I like".
6. **Case endings written attached.** घरात "in the house", मुलाला "to the boy", माझ्यासाठी "for me", त्याच्याबरोबर "with him". Hindi-style split ("घर मध्ये", "माझ्या साठी") is wrong. Prevention: attach suffixes; never break a line inside the word.
7. **Spoken neuter forms with anusvara.** Casual Marathi writes the spoken -ं: केलं, झालं, खरं, बरं (formal केले, झाले, खरे). Example: "That's true, right?" -> खरं आहे ना? Prevention: casual speech -> spoken forms consistently through the file; formal speech -> written forms (confidence: medium; native review).
8. **Particles carry English stress and tags.** च = "exactly/only/myself": "*I* did it" -> मीच केलं; पण = "even/also" or "but": "even I know" -> मलाही/मला पण माहीत आहे; tag "right?" -> ना? / हो ना?; "so..." topic -> तर... Prevention: use particles instead of extra words; keep them when cutting for CPS.
9. **Hindi interference.** Models slip Hindi words into Marathi: लेकिन -> पण, बहुत -> खूप, क्योंकि -> कारण, अभी -> आता, सच में -> खरंच, मैं -> मी, है -> आहे. Prevention: any Hindi function word is an error unless the speaker is quoted speaking Hindi.
10. **Negation and prohibition.** नाही (statement, after the verb: मी गेलो नाही "I didn't go"); prohibitive नको/नकोस (तू), नका (तुम्ही). "No, I don't want it" -> नको, मला नको. Prevention: नाही is never a prohibition.
11. **Compound verbs for completion/attitude.** "Just eat it" -> खाऊन घे; "I finished it off" -> संपवून टाकलं; "he left" -> तो निघून गेला. Bare खाल्लं/गेला can sound flat. Prevention: add घेणे/टाकणे/देणे/जाणे where English implies completion or suddenness.
12. **Kinship English leaves vague.** "uncle" -> काका (father's brother), मामा (mother's brother), काका/मामा by marriage; "aunt" -> आत्या (father's sister), मावशी (mother's sister), काकू, मामी; "cousin" -> चुलत/मामे/आते/मावस भाऊ/बहीण. Prevention: lineage from the pack; else कझिन / काका-काकू and flag.
13. **Numbers: लाख/कोटी.** "a million views" -> 10 लाख व्ह्यूज; "1.5 billion" -> 150 कोटी. Prevention: convert and recheck zeros (confidence: medium on YouTube preference vs मिलियन).
14. **Loanword spelling: ॲ/ऑ, no nukta.** Marathi writes English "a" in bat/app as ॲ or ॅ (ॲप, बॅग, हॅमिल्टन in the Netflix guide) and "o" in office as ऑ (ऑफिस); z/f without nukta (झिरो, फोन), unlike Hindi ज़/फ़. Prevention: Marathi conventions only; one spelling per name per file.
15. **Proper nouns, honorific names, calques.** Transliterate names (Netflix). Historic figures keep their honorific: छत्रपती शिवाजी महाराज, never bare "शिवाजी". Calques to avoid: "Have a good day" -> तुमचा दिवस छान जावो; "Take care" -> काळजी घ्या; "That makes sense" -> पटलं / बरोबर आहे (not ते अर्थ बनवतं). Western references stay, unexplained.

## 5. Idiom, humor, slang, profanity
- Idioms by sense; use a Marathi म्हण/वाक्प्रचार only if the tone matches ("piece of cake" -> डाव्या हाताचा मळ / एकदम सोपं).
- Fillers and slang: अरे, अगं, यार, बरं, खरंच, भारी ("awesome"), लय ("very", colloquial; use only if the pack marks a rustic/very casual voice), बस ("enough/that's it").
- Profanity (Netflix: same severity, do not add): mild exclamations च्यायला, अरे देवा, शी; insults गाढव ("idiot", lit. donkey), मूर्ख, भंकस ("bullshit/nonsense"). Family-sexual abuse words are far stronger than casual English "fuck"; use only for a targeted insult at that strength, and flag (confidence: medium).
- Keep in Devanagari: OMG -> ओह माय गॉड, cringe -> क्रिंज, vlog -> व्लॉग, subscribe -> सबस्क्राइब, brand and platform names.

## 6. Sensitive terminology (flag, never decide publication)
- Disability: अपंग (traditional) vs दिव्यांग (government term, criticized by some disability activists as patronising); मतिमंद is outdated for intellectual disability. Default: follow speaker stance, else neutral wording; flag (confidence: low).
- Sexual orientation and gender: समलिंगी, गे, लेस्बियन; ट्रान्सजेंडर; तृतीयपंथी (common respectful term). हिजडा and छक्का are used as insults: never introduce them.
- Caste: never add caste words; दलित is the self-name but its use is politically debated; flag any caste reference.
- Religion: "God/Oh my God" -> देव / अरे देवा (Hindu-coded but everyday Marathi); for a Muslim or Christian speaker per the pack, अल्लाह / येशू or ओह माय गॉड; flag.
- Politics and places: Mumbai (मुंबई, not बॉम्बे unless quoting the old name), Aurangabad/Osmanabad officially renamed छत्रपती संभाजीनगर / धाराशिव (2023, politically loaded: keep the English's name, flag); Belagavi/बेळगाव border dispute with Karnataka; Marathi-vs-Hindi language debates; Shivaji-related wording.

## 7. Typography and numbers
- Sentence end: period "." (Netflix Marathi guide examples end with "."), not the Hindi danda । (confidence: medium). ? and ! as in English.
- No space between text and punctuation. Ellipsis … (U+2026) only; mid-sentence continuation "…एका" with no space.
- Two speakers: hyphen with no space, one speaker per line: "-कुठे चाललास?" / "-घरी."
- Quotes: double " ", nested single ' '; titles in quotes, no italics.
- Numbers (Netflix): spell out 1-10, numerals from 11; sentence-initial numbers spelled out; ordinals पहिला…नववा, then 10वी, 12वी; decades "20 चे दशक"; decimals with "." (16.8); thousands with commas (50,000); time 8:30; no currency symbols: 10 डॉलर; % -> टक्के. Western digits (Netflix examples); Devanagari digits (१२३) are not used.
- Dates: day month year, 8 नोव्हेंबर 2026 (confidence: medium).
- Script: no capitals. Eyelash ra (तऱ्हा, दऱ्या "valleys" vs दर्या "ocean") is meaningful: keep the encoding the source text uses (ऱ U+0931 + virama) and never strip ZWJ/ZWNJ (confidence: low). ळ is a distinct letter (केळं, शाळा), never replace with ल.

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
    - keep to one line when it fits; if two lines, prefer bottom-heavy and never leave only one or two words on the top line
    - break after punctuation or before conjunctions (आणि, पण, कारण, म्हणून, जो/जे)
    - never break inside a word with attached case endings (माझ्यासाठी, घरात)
    - never separate a verb from its auxiliary, light verb or negation (करत आहे, खाऊन घे, गेलो नाही, करू नका)
    - never separate a number from its unit or currency word (10 डॉलर, 5 लाख)
    - dual speakers: hyphen without space at the start of each line, one speaker per line, each line a complete sentence
  source: https://partnerhelp.netflixstudios.com/hc/en-us/articles/4483518309907-Marathi-Timed-Text-Style-Guide (42 chars, 2 lines, 22 CPS adult, line shape, dual speakers); https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements (5/6 s min, 7 s max)
  confidence: medium
```
- **Counting note (creator decision 2026-11-09; every agent that counts Marathi line length must follow this note):** count what takes horizontal space on screen, the way Devanagari is actually read, not raw code points.
  - Count 1 each: every base letter (consonant or independent vowel), every spacing vowel sign that sits beside the letter (ा ि ी ो ौ ॉ, Unicode category Mc), every space, every punctuation mark, every digit.
  - Count 0: marks that sit above or below a letter and take no width (Unicode category Mn): virama ्, nukta ़, anusvara ं, chandrabindu ँ, candra ॅ, and the vowel signs ु ू ृ े ै.
  - Example: "म्हणून" = म + ह + ण + न = 4 (् and ू not counted).
  - This is exactly what `multilang_check.py` does with `counting: characters` (it skips Mn/Me), so the script result is the official count for Marathi. Do not count by hand with raw code points; if in doubt, run the script.
  - The earlier rule here (every code point counts) is replaced by this note.
- Children's content: 18 CPS (Netflix), only if the pack marks a kids' audience.

## 9. YouTube
- Subtitle language: "Marathi", code mr (language-config; ISO 639-1). YouTube Help lists "Marathi" in the automatic-captions list and shows the native label मराठी. Korean UI label (마라티어) not verified.
- Script: Devanagari only; no Latin variant expected. File encoding UTF-8.

## 10. Quality red flags
- Hindi words or grammar in Marathi text (है, लेकिन, बहुत, "मीने", separated postpositions, nukta letters फ़/ज़).
- तुम्ही mixed with तू-forms (नकोस, bare imperative) in one pair; आम्ही where viewers are included.
- Missing/wrong speaker gender on मी and तू verbs; ergative verb agreeing with the subject instead of the object.
- Calques: मी आवडतो for "I like", माझ्याकडे बहीण आहे, ते अर्थ बनवतं.
- Mixed spoken and formal spellings (केलं and केले) in one file; missing ॲ/ऑ in loanwords; ळ replaced by ल.
- Danda । instead of "."; three dots; spaces before ? or !; Devanagari digits.
- million/billion not converted or zeros wrong; profanity escalated or erased.
- Back-checker and specialist must check: address level per pair, inclusive/exclusive we, gender on every first/second-person verb, ergative agreement, Hindi leakage, and 42 x 2 / 22 CPS.

## 11. Default decisions for the language-specialist
- Viewers -> तुम्ही + मित्रांनो; peers, friends, partner -> तू; elders -> तुम्ही and honorific plural in the third person unless the pack shows affectionate singular (आई म्हणाली).
- "we" including the viewer -> आपण; team/family only -> आम्ही; unclear -> follow intent; if still unclear, आपण in general statements, आम्ही in reports of what the speaker's side did.
- Unknown gender: future or dative construction, else तुम्ही forms; flag.
- Casual speech: spoken anusvara forms (केलं) consistently; formal speech: written forms.
- Unknown kinship lineage -> कझिन / काका / मावशी-style generic; flag.
- CPS cuts: drop fillers and repeated subjects first, prefer the shorter of loan vs native (टाइम / वेळ); never cut च, ना, पण when they carry tone.

## 12. Confidence and limits
- Limits (42 chars, 2 lines, 22 CPS, 0.833-7 s) come from the official Netflix Marathi guide and general requirements fetched this session; Netflix does not state the counting method for combining marks; the project's method is the counting note in section 8 (confidence: medium).
- Needs native review: period vs danda (inferred from Netflix examples); spoken vs written neuter spelling (केलं/केले) for subtitles; date format; लाख/कोटी vs मिलियन on YouTube; profanity strength ranking; disability and caste term defaults; eyelash-ra encoding; non-binary forms; YouTube Korean UI label.
