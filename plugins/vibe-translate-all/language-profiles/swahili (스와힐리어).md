---
language: Swahili
language_ko: 스와힐리어
language_code: sw
profile_file: swahili (스와힐리어).md
rank_tier: Tier 3 (multi-language-reference/language-config.md)
created: 2026-11-08
sources:
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617 (Netflix Timed Text General Requirements: max 2 lines, min 5/6 s, max 7 s per event)
  - https://partnerhelp.netflixstudios.com/hc/en-us/sections/22463232153235-Timed-Text-Style-Guides (checked 2026-11-08: no Swahili guide listed on either page)
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/40460648109715-Zulu-Timed-Text-Style-Guide (closest Bantu analogue: 42 chars/line, 17 CPS interlingual adult, U+2026 ellipsis, straight quotes; used only as an analogue)
  - https://sites.google.com/pculture.org/amplifying-voices/subtitling-guidelines (Amara/PCF: 42 chars/line for most languages, 2 lines, 1-7 s)
  - https://github.com/mozilla-l10n/styleguides/blob/main/docs/sw/README.md (Mozilla Swahili style guide: gender neutrality, kufunga ndoa, "Kompyuta ya Tom", rafiki/marafiki, do not follow English structure)
  - https://en.wikipedia.org/wiki/Swahili_language (standard based on Kiunguja; BAKITA, CHAKITA; Latin orthography, ch/sh/ng'/ny)
  - https://en.wikipedia.org/wiki/Swahili_grammar (noun classes, subject/negative prefixes, -li-/-na-/-me-/-ta-/-ku-, object and reflexive prefixes, possessives, pro-drop, yeye = he/she)
  - https://openbooks.library.baylor.edu/elementaryswahili1/?p=376 and https://en.wikiversity.org/wiki/Swahili_I/Numbers_and_Time (Swahili time: saa moja asubuhi = 7 a.m.)
  - https://unicode.org/cldr/charts/41/verify/numbers/sw.html (CLDR sw examples 1,000,000 and 1.1)
  - https://en.wikipedia.org/wiki/Sheng_slang (Sheng: Nairobi youth Swahili-English code)
  - https://kaikki.org/dictionary/Swahili/meaning/s/sh/shoga.html and https://africasacountry.com/2026/09/who-killed-the-shoga and https://wisc.pb.unizin.org/jinsianamapenzi/chapter/engaging (shoga / ushoga senses and connotation)
  - https://www.humandignitytrust.org/country-profile/tanzania/ and https://theconversation.com/explainer-whats-at-stake-in-kenyan-court-case-on-gay-rights-112317 (criminalisation of same-sex acts in Tanzania and Kenya)
  - https://www.langmedia.fivecolleges.edu/resources/tanzania/basic-communications/greetings-and-partings (shikamoo / marahaba for elders)
overall_confidence: medium
native_review_recommended: true
native_reviewed: false
---

# Swahili (스와힐리어): English -> Swahili translation profile

## 1. Target variety and audience
- Standard Swahili (Kiswahili sanifu), Latin script, based on Zanzibar Kiunguja and promoted by BAKITA (Tanzania) and CHAKITA (Kenya). Write the common standard that both Tanzanian and Kenyan viewers read without effort.
- Avoid Sheng (Nairobi Swahili-English youth code) and heavy Tanzanian street slang: both are regional and change fast. Allowed: the usual spoken contractions of standard Swahili (nataka, naenda for ninataka, ninaenda).
- Audience: Tanzania, Kenya, Uganda, eastern DR Congo, Rwanda/Burundi. Many viewers speak Swahili as a second language, so clear standard grammar matters more than local colour.

## 2. Register and address
- Swahili has no T/V pronoun pair and no verb-level honorific forms. Respect comes from greetings, titles and kin terms, not from the verb.
- Default for creator videos: friendly conversational standard; second-person plural to the audience (Karibuni, Asanteni, Angalieni "look, all of you").
- Map the context pack's relationship cues:
  - same-age friends, partners, younger people -> first name, wewe, plain imperative ("Njoo!");
  - older but close (older sibling, senior friend, Korean hyung/oppa/unni/noona) -> "Kaka" (older brother figure) / "Dada" (older sister figure) as address, still wewe;
  - parents, teachers, bosses, elders -> "Mama", "Baba", "Mwalimu", "Bosi", "Mzee" (elderly man) / "Bibi" (grandmother) as address; polite subjunctive requests ("Naomba unisaidie" "may I ask you to help me") instead of bare imperatives;
  - greetings to elders: "Shikamoo" (reply "Marahaba"); use only where the English has a respectful greeting to an elder.
- Keep one address term per speaker pair for the whole video and note it.

## 3. Pronouns, gender and number
- No grammatical gender. "yeye" and the prefix a- mean he or she; "-ake" means his/her/its. English "he/she" contrast is lost; restore it with a noun (mvulana/msichana, kaka/dada, mwanaume/mwanamke) only when gender is the point.
- Singular "they" -> yeye (a-); plural "they" -> wao (wa-). Neutral by default.
- Gendered verbs exist: kuoa (a man marries), kuolewa (a woman is married). If the spouse's or speaker's gender is unknown, use "kufunga ndoa" (to get married, neutral) and put it on the specialist's list.
- Pro-drop: the subject prefix on the verb carries the person; independent pronouns (mimi, wewe, sisi...) are for emphasis or contrast only.
- "you" must choose singular (wewe, u-/hu-) or plural (ninyi/nyinyi, m-/ham-, imperative -eni). "you guys" -> ninyi. Use the pack's addressee field.

## 4. English -> Swahili contrasts (core)
1. **Noun-class concord.** Every adjective, possessive, demonstrative, numeral and verb agrees with the noun's class. Example: "my book" -> "kitabu changu", not "kitabu yangu"; "my books" -> "vitabu vyangu". Kin and friend nouns take class 9/10 forms: "rafiki yangu" (my friend), "rafiki zangu" (my friends). Prevention: check each agreement chain; this is the most frequent machine error.
2. **Stative perfect -me- for English "be + adjective".** English "I'm tired / full / late / asleep" is a state; Swahili uses the perfect of a verb. Example: "I'm so tired" -> "Nimechoka sana"; "I'm full" -> "Nimeshiba"; "He's asleep" -> "Amelala". Calques like "Mimi ni mchovu" sound foreign. Prevention: for states, look for a verb with -me-.
3. **Negation changes the verb form, not just a word.** Present negative changes prefix and final vowel: "I don't know" -> "Sijui" (not "Mimi sijua"); past negative uses -ku-: "I didn't know" -> "Sikujua"; "not yet" uses -ja-: "I haven't eaten yet" -> "Sijala bado". Prevention: never add "si/hapana" in front of a positive verb.
4. **-li- vs -me-.** English simple past and present perfect do not map one-to-one. "I just arrived" -> "Nimefika sasa hivi" (-me-, result still relevant); "I arrived yesterday" -> "Nilifika jana" (-li-, finished past). Prevention: -me- for "just / already / have done" and current results; -li- with a past time word.
5. **Swahili time.** Hours are counted from about 6 a.m. Example: "at 8 a.m." -> "saa mbili asubuhi" (literally hour two); "at 7 p.m." -> "saa moja usiku"; "3 p.m." -> "saa tisa mchana". Writing "saa nane" for 8 a.m. is a factual error (it means 2 p.m.). Prevention: subtract 6 (or add 6) and always add asubuhi/mchana/jioni/usiku. If the English gives digits like "8:30", keep the meaning, not the digit.
6. **English prepositions become verb extensions.** "cook for me" -> "nipikie" (applicative -i-/-e-); "she made me laugh" -> "alinichekesha" (causative -sh-); "I was told" -> "niliambiwa" (passive -w-). Overusing "kwa ajili yangu" or "ilifanywa na" is a calque. Prevention: prefer the verb extension in speech.
7. **Object marker on human objects.** Swahili normally marks a definite human object on the verb. Example: "I saw Juma" -> "Nilimwona Juma"; "I love you" -> "Nakupenda". Missing the marker sounds broken. Prevention: add -m(w)-, -ku-, -wa-, -ni-, -tu- for people.
8. **"want/let's" use the subjunctive, not an infinitive.** "I want you to come" -> "Nataka uje" (not "Nataka wewe kuja"); "Let's go" -> "Twende"; "Let's try it" -> "Tujaribu". Prevention: verb of wanting/asking + subjunctive ending -e.
9. **Location and "have" are not "ni".** "He's at home" -> "Yuko nyumbani" (not "Yeye ni nyumbani"); "I have a question" -> "Nina swali"; "I don't have money" -> "Sina pesa"; "There's a problem" -> "Kuna tatizo". Prevention: ni/si = "is/is not" (identity); -ko/-po/-mo for place; kuwa na for having.
10. **"sorry" splits into samahani and pole.** Apology -> "Samahani" (I apologise); sympathy -> "Pole" ("Sorry you're sick" -> "Pole, umeumwa"). "I'm sorry for your loss" with "samahani" sounds like admitting guilt. Prevention: read the speech act in the intent field.
11. **Yes/no answers to negative questions.** In Swahili, "ndiyo" confirms the statement as asked: "Hukula?" (You didn't eat?) - "Ndiyo, sikula" (Right, I didn't). English "No, I didn't" rendered "Hapana, sikula" can confuse (confidence: low). Prevention: always keep the verb after ndiyo/hapana so the meaning is explicit.
12. **Head-first noun phrases, ki- for language and manner.** "Korean food" -> "chakula cha Kikorea"; "my best friend" -> "rafiki yangu mkubwa / rafiki yangu wa karibu sana"; "Tom's computer" -> "kompyuta ya Tom" (no 's). Korea = country, Mkorea/Wakorea = person/people, Kikorea = language or Korean-style. Prevention: reorder every English noun phrase; never use English possessive 's.
13. **Proper nouns and Korean terms.** Keep the English romanization of Korean names and places (Seoul, Busan). Korean food words stay (kimchi, tteokbokki) with a short gloss only if the English has one. Korean sibling-style address: see section 2. Brand/platform names unchanged.
14. **Loanwords and false friends.** Established loans are fine: video, picha, simu, kompyuta, intaneti/mtandao. Pitfalls: "sasa hivi" means right now, not "nowadays" (siku hizi); "bado" means still / not yet depending on polarity; "pesa" (money) vs "peza" (wrong spelling); "baba/mama" are also respectful address for any older man/woman, not only parents. English "actually" -> "kwa kweli"/"kumbe" (surprise discovery), not a loan.
15. **Culture-specific references.** Korean school years -> "kidato cha ..." (Tanzanian/Kenyan secondary forms) only if the pack asks for adaptation; otherwise "mwaka wa pili wa sekondari". Do not localise holidays or money; amounts stay in won (section 7).

## 5. Idiom, humor, slang, profanity
- Translate effect, not image: "piece of cake" -> "rahisi sana"/"kitu kidogo"; "I'm dead (laughing)" -> "Nimecheka hadi basi"; "Oh my God" -> "Mungu wangu!" / "Jamani!"; "wow" -> "Lo!", "Aisee!"; "no way" -> "Haiwezekani!"; surprise discovery "turns out" -> "Kumbe".
- Profanity scale (match intensity, do not censor; confidence: medium): mild "Dah", "mjinga" (idiot); medium "mpumbavu" (fool, strong in Tanzania), "mshenzi" (savage/jerk), "shit" -> "mavi" (literal, crude); strong sexual slurs ("kuma", "malaya") only if the English is equally strong and targeted. English "fuck" as an intensifier has no neutral Swahili equivalent: use an intensifier ("kabisa", "sana tu") or exclamation ("Dah!") and log the choice.
- Keep as-is: OK, like, subscribe (or "jiunge na chaneli"), vlog, mukbang, K-pop, emoji.

## 6. Sensitive terminology
- LGBTQ (high sensitivity; flag, do not decide publication): consensual same-sex acts are criminalised under the Penal Codes of Tanzania and Kenya ("unnatural offences", Kenya s.162), and Uganda passed a harsh law in 2023. Translation of LGBTQ content can carry legal and safety implications for viewers in the region. The specialist flags it; publication is the creator's decision via the main agent.
  - Neutral terms: "mapenzi ya jinsia moja" (same-sex love), "wapenzi wa jinsia moja" (same-sex partners; confidence: low), "gay/gei", "msagaji" (lesbian; connotation contested, confidence: low), "mtu aliyebadili jinsia" (trans person, descriptive).
  - Avoid: "shoga"/"ushoga" for gay men (often derogatory; also means a woman's close female friend in Tanzanian usage, so it is ambiguous), "hanithi/khanithi" (derogatory).
  - "Coming out" -> "kujitokeza hadharani kuhusu mwelekeo wangu" or keep "coming out" with a gloss.
- Religion: large Christian and Muslim populations. "God" -> "Mungu" (used by both). "Inshallah" -> "Mungu akipenda". Translate pork/alcohol accurately ("nyama ya nguruwe", "pombe").
- Disability: "mtu mwenye ulemavu" (person with a disability); avoid "kilema" (dated, pejorative), "kiziwi/kipofu" with ki- class can sound diminishing: "mtu asiyeona", "mtu asiyesikia" (confidence: medium).
- Albinism: "mtu mwenye ualbino"; never "zeruzeru" (slur; persons with albinism face violence in the region).
- Politics: Kenyan elections, Zanzibar union, ethnic labels: translate literally, flag.

## 7. Typography and numbers
- Latin alphabet only; no diacritics. Keep the apostrophe in "ng'" (ng'ombe "cow"); dropping it changes the sound and is a spelling error.
- Numbers follow the noun; 1-5 and 8 agree with the class: "watu watatu" (three people), "vitabu vitatu" (three books), but sita, saba, tisa, kumi do not change. Ordinals: "-a kwanza", "-a pili" ("siku ya kwanza" = first day). In subtitles prefer numerals above ten; small counts in words when CPS allows.
- Separators: comma for thousands, point for decimals in East African press and CLDR sw samples ("1,000,000", "1.5") (confidence: medium; Mozilla's guide conflicts).
- Currency: noun first: "won 50,000", "dola 20", "shilingi 500". Do not convert.
- Dates: "8 Novemba 2026"; days/months capitalised: Jumatatu, Januari. Time: see 4.5.
- Capitalise names of languages and peoples: Kiswahili, Kikorea, Wakorea.
- Quotes: straight double " ", nested ' '. Ellipsis U+2026. Dual speakers: "-" at line start per the Zulu Netflix analogue (no space); confidence: medium.
- Agglutination makes words long ("hatukumwambia" = we didn't tell him/her): never split a word across lines.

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
    - keep on one line unless it exceeds 42 characters
    - bottom-heavy shape; do not leave one or two words alone on the top line
    - never split a verb word (subject-tense-object-stem is one word) or separate a noun from its agreeing adjective, possessive or numeral
    - do not separate a noun from its -a connective phrase (chakula cha Kikorea), or a first name from a family name
    - break before conjunctions (na, lakini, kwa sababu, kama, ili) rather than after them
    - one speaker per line, each line starting with "-" for dual speakers
  source: estimated (no Swahili guide exists; lines and durations from https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617, 42 / 17 from the Netflix Zulu guide as a Bantu analogue https://partnerhelp.netflixstudios.com/hc/en-us/articles/40460648109715-Zulu-Timed-Text-Style-Guide)
  confidence: low
```
- Swahili text is usually longer than English (agglutinated verbs, -a phrases). Shorten by dropping emphatic pronouns, using contracted present forms (nataka), and short connectors.

## 9. YouTube
- Name "Swahili", code "sw" (ISO 639-1, matches language-config.md). Korean UI label expected "스와힐리어". Neither the English nor the Korean Studio label was verified in YouTube Studio during this research (confidence: medium). No regional variant (sw-KE/sw-TZ) is needed; use plain "sw". Encoding UTF-8 (ASCII letters plus the straight apostrophe).

## 10. Quality red flags
- Wrong class concord (kitabu yangu, watu mbili instead of watu wawili).
- Negation built with a separate word ("si-jua" errors, "hapana nakula").
- English "be + adjective" calques instead of -me- statives; -li-/-me- swapped.
- Time stated in English hour numbers with Swahili words (saa nane for 8 a.m.).
- Missing object markers for people; infinitive instead of subjunctive after "want".
- Samahani/pole confusion; singular "you" for the whole audience.
- Sheng or Kenyan-only/Tanzanian-only slang in a neutral video; English code-switching beyond what the tone needs.
- Profanity softened or made sharper; "shoga" for gay men.
- Back-checker and specialist double-check: concord chains, negation, time conversion, address terms, LGBTQ wording.

## 11. Default decisions for the language-specialist
- Variety: common standard Swahili; no Sheng.
- Audience address: plural (ninyi, -eni imperatives, Asanteni).
- Older close person: Kaka/Dada; elders: Mama/Baba/Mzee + polite subjunctive requests.
- Unknown gender: yeye / a-; marriage "kufunga ndoa"; flag.
- Clock times: Swahili time with asubuhi/mchana/jioni/usiku.
- Spelling of "you pl.": "ninyi" (Tanzanian standard; "nyinyi" also correct, common in Kenya); pick one per file.
- Loanwords: widely used ones (video, simu, picha) yes; coin nothing new.
- Profanity: same intensity tier as the English (section 5).

## 12. Confidence and limits
- No Swahili-specific timed-text guide was found (Netflix list checked 2026-11-08). 42 chars / 17 CPS are estimates borrowed from the Netflix Zulu guide and generic 42-char practice: confidence low. Lines and durations from Netflix general rules: confidence medium.
- YouTube Studio name/code not checked in the Studio UI.
- Native review needed for: yes/no polarity after negative questions (4.11, low); profanity tiers (5, medium); LGBTQ terms msagaji / wapenzi wa jinsia moja (6, low); disability terms (6, medium); number separators (7, medium); dual-speaker dash form (7, medium); Kaka/Dada mapping of Korean address terms (2, medium); ninyi vs nyinyi preference.
- Legal situation for LGBTQ content (Tanzania, Kenya, Uganda) is flagged only; not a translation decision.
