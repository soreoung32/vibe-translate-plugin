---
language: Georgian
language_ko: 조지아어
language_code: ka
profile_file: georgian (조지아어).md
rank_tier: 4
created: 2026-11-09
sources:
  - https://en.wikipedia.org/wiki/Georgian_grammar (7 cases, ergative in aorist, dative subjects of indirect verbs, perfect = unwitnessed, no plural after numerals "xuti k'atsi", pro-drop, preverbs mi-/mo-, version vowels, polite "tu")
  - https://ka.wikipedia.org/wiki/სამხრეთი_კორეა (Georgian forms "სეული", "პუსანი", "იუნ სოკ იოლი", "პან გი მუნი", "ლი ჯე მიონგი"; „ “ quotes; space thousands, decimal comma; "მე-13" ordinal)
  - https://sublearn.com/learn/ka/grammar/chapter/formal-registers (formal address requires plural verb: "ბატონო გიორგი, თქვენ ხართ"; secondary source)
  - https://www.uni-trier.de/fileadmin/fb2/DGF/AGs/AG05/DGfS2026_AG5_11_Gabunia.pdf (addressee plural/polite enclitic =t)
  - https://www.gzaat.org/ge/news/334 (polite 2nd-person plural "თქვენობითი" in teacher-student use)
  - https://dspace.nau.edu.ua/handle/NAU/62888 (quotative particle -მეთქი)
  - https://cavac.at/cavacopedia/Quotative (-მეთქი 1st person, -ო 2nd/3rd person, -თქო)
  - https://unicode.org/L2/L2016/16034-n4707-georgian.pdf (Mtavruli never used as true capitals; only all-caps titles)
  - https://r12a.github.io/scripts/georgian/ka.html („ “ and « » with Georgian)
  - https://typotheque.com/fonts/georgian („…“ commonly used)
  - https://en.wikipedia.org/wiki/Georgian_anti-LGBTQ_law (Law on Family Values and Protection of Minors, passed 17 Sep 2024, signed by Speaker 3 Oct 2024; media/broadcast restrictions)
  - https://manage.matsne.gov.ge/en/document/view/6283110 (official law text)
  - https://frontnews.ge/en/news/ruling-party-mp-appeals-eu-to-remove-term-south-ossetia-from-official-docs ("Tskhinvali region" vs "South Ossetia")
  - https://backlothelp.netflix.com/hc/en-us/articles/215758617 (Netflix general requirements; no Georgian guide found)
  - https://thenextweb.com/news/now-you-can-browse-youtube-in-15-new-languages (YouTube added Georgian UI, 2015)
  - https://developers.google.com/youtube/v3/docs/i18nLanguages (YouTube language list reference; contents not retrieved)
overall_confidence: low
native_review_recommended: true
native_reviewed: false
---

# Georgian (조지아어): English -> Georgian translation profile

## 1. Target variety and audience
- Standard literary Georgian (Tbilisi-based norm) in **Mkhedruli** script only. Never output Latin transliteration ("Translit" like "gamarjoba") or Russian; never use Mtavruli letters (U+1C90-) in subtitles.
- Audience: Georgia and diaspora. Many older viewers also read Russian, younger ones English; viewers choosing Georgian subtitles expect clean Georgian, not Russianisms.

## 2. Register and address
- English "you" hides the choice between **შენ** (T, singular) and **თქვენ** (V, and all plurals). V takes the **plural verb**: "როგორ ხარ?" (T) vs "როგორ ხართ?" (V/plural) (sublearn). The =თ addressee marker also appears in "გამარჯობათ", "გმადლობთ".
- Creator -> audience: plural, which is automatically polite: "მეგობრებო" (friends, vocative), "გამოიწერეთ არხი" (subscribe). Default friendly-polite, not bureaucratic.
- Between people in the video: map the context pack's hierarchy. Older/senior/stranger -> თქვენ; peers, younger, close friends, often own parents -> შენ. Fix one form per pair; switch only where the pack shows the relationship changing.
- Honorific suppletive verbs exist for elevated respect: "მობრძანდით" (please come), "მიირთვით" (please eat), "როგორ ბრძანდებით?" (how are you, very polite). Use only where the pack marks strong deference; otherwise ordinary plural is enough.
- Address titles: "ბატონო" (sir) / "ქალბატონო" (madam) + first name ("ქალბატონო ნინო") for respectful address; English "Mr. Kim" -> "ბატონი კიმი".

## 3. Pronouns, gender and number
- No grammatical gender: "ის" = he/she/it. English he/she information is lost; if a joke or reveal depends on it, add "ბიჭი" (boy/guy), "გოგო" (girl), "კაცი", "ქალი". Singular "they" -> "ის", no problem.
- Pro-drop: the verb encodes subject AND object persons ("მიყვარხარ" = I love you). Drop pronouns except for contrast.
- After numerals and quantifiers the noun is singular: "ხუთი წელი" (five years), never "ხუთი წლები" (Wikipedia).
- Plural "you" vs polite "you" look identical: when English "you" is ambiguous, the context pack decides whether the verb is plural.

## 4. English -> Georgian contrasts (core)
1. **Subject case changes with tense (split ergativity).** English subject never changes; Georgian transitive subjects take the ergative -მა in the aorist: "ჩემი და მეუბნება" (my sister tells me) vs "ჩემმა დამ მითხრა" (my sister told me). Prevention: check the case of every past-tense subject; nominative subjects with aorist transitive verbs are a top AI error.
2. **Dative-subject verbs.** "I want / love / have / need" use dative experiencers: "მინდა" (I want), "მიყვარს" (I love it), "მჭირდება" (I need). "My mom loves it" -> "დედაჩემს უყვარს", not "დედაჩემი უყვარს".
3. **"Have": animate vs inanimate.** English one verb; Georgian "მაქვს" (things) vs "მყავს" (people, animals): "მანქანა მაქვს" (I have a car), "ძაღლი მყავს" (I have a dog), "ორი და მყავს" (I have two sisters).
4. **Quotative particles.** Retold speech is marked inside the quote: -მეთქი (my own words), -ო (someone else's words), -თქო (passing on). "I told him, don't go" -> "ვუთხარი, არ წახვიდე-მეთქი"; "She said she's tired" -> "დაღლილი ვარო, მითხრა" (sources: NAU, Quotative). Prevention: in storytelling blocks use the particle instead of English-style "that"-clauses; one per quoted clause.
5. **Unwitnessed / "turns out" perfect.** English "he already left" says nothing about evidence; Georgian "უკვე წავიდა" (witnessed) vs "თურმე უკვე წასულა" (apparently/found out). "Turns out I forgot it" -> "თურმე დამვიწყებია". Prevention: use the perfect only for hearsay/discovery shown in the English or intent; plain aorist for the speaker's own experience.
6. **Aspect via preverbs.** English simple past covers both; Georgian "ვწერდი" (I was writing) vs "დავწერე" (I wrote, done). Future = preverb + present: "გავაკეთებ" (I'll do it). Preverbs also mark direction: "მივდივარ" (I'm going there) vs "მოვდივარ" (I'm coming here). Prevention: choose from the English context; "I'm coming!" toward the listener is "მოვდივარ!".
7. **Kinship terms by lineage.** "aunt" -> "დეიდა" (mother's sister) / "მამიდა" (father's sister); "cousin" -> "დეიდაშვილი / მამიდაშვილი / ბიძაშვილი". Prevention: lineage from the context pack; if unknown, "ბიცოლა/ბიძა" are not safe fallbacks; use "ჩემი ნათესავი" (my relative) and list it for the specialist (confidence: low).
8. **Korean names: Georgian script + nominative -ი.** Established forms: "სეული", "პუსანი", "იუნ სოკ იოლი", "პან გი მუნი" (ka.wikipedia). Korean lax ㅂ/ㄱ/ㄷ/ㅈ follow the Russian-mediated tradition with ejectives (პუსანი, not "ბუსანი" from English "Busan"). Case suffixes attach to the name: "სეულში" (in Seoul), "სეულიდან" (from Seoul). Prevention: Glossary > Georgian Wikipedia/media form > analogy (confidence: low for new names).
9. **Latin brands and suffixes.** Keep "YouTube", "Instagram", "BTS" in Latin; attach postpositions with a hyphen: "YouTube-ზე" (on YouTube), "BTS-ის" (BTS's) (common practice; confidence: low). Do not capitalize Georgian words after them (item 7.1).
10. **Internationalism false friends (via Russian).** "actually" -> "სინამდვილეში / რეალურად", not "აქტუალურად" (= topically); "sympathetic" -> "თანამგრძნობი", not "სიმპათიური" (= good-looking); "magazine" -> "ჟურნალი", not "მაღაზია" (= shop); "realize" -> "მივხვდი", not "განვახორციელე" (= implemented).
11. **Calques.** "That makes sense" -> "ლოგიკურია / გასაგებია", not "აზრი აქვს" in every case; "I'm so excited" -> "მოუთმენლად ველი" (can't wait) or "ძალიან აღელვებული ვარ" by context; "Take care" -> "თავს გაუფრთხილდი". Translate function.
12. **Culture references.** Currency: "10 000 ვონი", no conversion. Korean terms (oppa, unnie) only if the pack shows fandom context; otherwise translate the relationship.

## 5. Idiom, humor, slang, profanity
- Translate the effect: "piece of cake" -> "ძალიან მარტივია / ეგ რა არის"; "I'm dead" (laughing) -> "სიცილით მოვკვდი".
- Profanity: strong Georgian swearing is typically mother-related and very offensive; mild: "ჯანდაბა" (damn), "ეშმაკმა დალახვროს" (devil take it). Keep the English intensity; use the strong register only when the pack marks maximal intensity, and flag it (confidence: low).
- Endearments are common and not romantic: "გენაცვალე", "შენი ჭირიმე" (dear) can render warm "sweetie/buddy" between close people (confidence: low).

## 6. Sensitive terminology
- **LGBT (legal sensitivity):** the Law on Family Values and Protection of Minors (passed 17 Sep 2024, signed by the Speaker 3 Oct 2024) restricts "promoting" same-sex relationships and gender identity in media, broadcasting and advertising (Wikipedia; matsne.gov.ge). Flag any LGBT content for the main agent; never decide publication. Neutral terms: "ლგბტ", "გეი", "ლესბოსელი", "ბისექსუალი", "ტრანსგენდერი ადამიანი", "ქვიარი". Avoid Russian-derived slurs and moralizing words ("გარყვნილი" = depraved).
- Territories: Abkhazia "აფხაზეთი"; Georgian official usage is "ცხინვალის რეგიონი" (also "სამაჩაბლო"); "სამხრეთ ოსეთი" is politically loaded in Georgia (frontnews). Use what the English says only if it matters; flag.
- Disability: "შეზღუდული შესაძლებლობის მქონე პირი" (person with disabilities; official) (confidence: medium).
- Religion: Georgian Orthodox Church is highly respected; translate religious content literally; flag jokes about it.

## 7. Typography and numbers
- **Unicameral script.** No capitals: English capitalization (sentence start, names, "I") has no Georgian equivalent; never insert Mtavruli (Unicode L2/16-034).
- Quotes „ “ (low-high): „გამარჯობა“ (ka.wikipedia, typotheque). Ellipsis "…". Two speakers: each line starts with "- ".
- Numbers: space thousands "10 000", decimal comma "2,5" (ka.wikipedia; usage inconsistent, confidence: medium). Ordinals: "მე-" prefix with hyphen: "მე-5", "მე-13"; exceptions: "პირველი" (1st).
- Number words are vigesimal ("ოცდაათი" = 30, "ორმოცდახუთი" = 45); prefer digits for 11+.
- Dates "9 ნოემბერი, 2026" or "09.11.2026"; months lowercase by default (no case).
- Hyphen links quotative particles and suffixes on Latin/digits: "წახვიდე-მეთქი", "2026-ში".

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
    - keep postpositional suffixes and hyphenated particles (-მეთქი, -ო, -ზე) with their word
    - keep ბატონო/ქალბატონო with the following name
    - keep a number with its noun and an ordinal "მე-" with its digit
    - keep all syllables of a Korean name on one line
    - do not separate the negation "არ"/"ვერ"/"ნუ" from its verb
    - each speaker on its own line starting with "- "
  source: estimated
  confidence: low
```
- No Georgian platform guide found (Netflix has none). Values estimated from Netflix general requirements and the project's Latin/Cyrillic-alphabet convention. Georgian agglutinative verbs are long, so blocks will run over more often than English.

## 9. YouTube
- Language "Georgian", native "ქართული", code **ka** (YouTube UI language since 2015, TNW; matches language-config). Korean UI label expected "조지아어" (older Korean name "그루지야어" possible); caption-language list not verified in YouTube Studio this session. No script subtag. UTF-8 only (legacy AcadNusx-style fonts render Latin letters as Georgian; never use them).

## 10. Quality red flags
- Nominative instead of ergative subject in aorist; missing dative subject with "მინდა/მიყვარს".
- მაქვს/მყავს confusion; plural noun after numerals.
- შენ/თქვენ drift; singular verb with თქვენ.
- Missing quotative -ო/-მეთქი in retold speech; "რომ"-clauses calqued from English everywhere.
- Unwitnessed perfect for the speaker's own events, or missing for "turns out".
- Korean names from English romanization ("ბუსანი"); Latin "translit" or Mtavruli in the output; Russianisms.
- Back-checker and specialist must check cases (ergative/dative), address form, quotatives, evidentials, kinship.

## 11. Default decisions for the language-specialist
- Audience: plural თქვენ forms. Elders/strangers: თქვენ. Peers/younger/family: შენ.
- Honorific verbs (ბრძანდებით, მიირთვით) only on strong deference cues.
- Evidential: aorist for speaker's experience; perfect only with "turns out/apparently" or intent hearsay.
- Unknown lineage aunt/cousin: "ნათესავი" fallback + flag.
- Names: Glossary > Georgian Wikipedia/media form > analogy with ejective convention.
- Profanity: same intensity; avoid mother-insults unless maximal intensity is confirmed; flag.

## 12. Confidence and limits
- Overall confidence low (Tier 4, no native reviewer, no Georgian subtitle guide). Native review recommended.
- Subtitle limits: estimated, low.
- Low confidence / native review: Korean-name transliteration for new names; hyphen suffixes on Latin brands; kinship fallback; profanity and endearment mappings; decimal-comma consistency; disability term; calque alternatives in 4.11.
- YouTube Studio caption label and Korean UI name not verified directly.
- Legal status of LGBT content: law text cited, enforcement not researched; publication decisions are outside this profile.
