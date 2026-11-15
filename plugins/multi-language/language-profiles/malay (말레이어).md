---
language: Malay
language_ko: 말레이어
language_code: ms
profile_file: malay (말레이어).md
rank_tier: see multi-language-reference/language-config.md
created: 2026-11-08
sources:
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/115002675707-Malay-Timed-Text-Style-Guide (Netflix Malay guide: 42 chars/line, max 2 lines, 17 CPS adult; nak/tak/dah/takkan allowed; "tahu/mahu/beritahu", Indonesian "tau/mau/beritau" not permitted; 1-9 spelled out; thousands comma 4,000; time 9.23 pagi; U+2026 ellipsis; curly double quotes; "- " dual speakers; never censor; En./Pn./Dr.; references prpm.dbp.gov.my and carikata.my)
  - https://www.languagesunlimited.com/?p=17279 (Netflix general requirements summary: min 5/6 s, max 7 s per event)
  - https://backlothelp.netflix.com/hc/en-us/articles/215758617 (Netflix Timed Text General Requirements; not fetched)
  - https://www.1stopasia.com/blog/bahasa-melayu-vs-bahasa-indonesia-localization/ (baja, butuh, kualiti vs kualitas; do not reuse Indonesian translations)
  - https://iyeszin.github.io/malay-learning/culture-3 (Malay/Indonesian false friends: percuma, kereta, pusing)
  - https://ling-app.com/blog/malay-and-indonesian/ (Malay vs Indonesian differences)
  - https://preply.com/en/blog/malay-pronouns/ and https://ling-app.com/blog/malay-pronouns/ (saya/aku, awak/kau/kamu/anda; awak safe, kau intimate)
  - https://www.italki.com/post/question-223252 (forum: avoid aku/kau/awak with elders and bosses; saya + title)
  - https://prpm.dbp.gov.my/ (DBP reference portal, cited by Netflix; not fetched)
  - https://developers.google.com/youtube/v3/docs/i18nLanguages (YouTube language codes are BCP-47; Malay entry not directly verified)
overall_confidence: medium
native_review_recommended: true
native_reviewed: false
---

# Malay (말레이어): English -> Malay translation profile

## 1. Target variety and audience
- Malaysian standard Malay (Bahasa Melayu / Bahasa Malaysia), Latin (Rumi) script, spelling per Dewan Bahasa dan Pustaka (DBP; prpm.dbp.gov.my). Not Jawi. Not Indonesian: different vocabulary, spelling and pronouns (see 4.1).
- Register: light spoken standard with the colloquial short forms Netflix explicitly allows (tak, nak, dah, takkan) plus common particles (lah, kan, je). Netflix says "avoid slang, regional dialect": no Kelantan/Terengganu/Northern dialect, no heavy Manglish unless the context pack shows it.
- YouTube audience: young, mobile, multi-ethnic Malaysia (Malay, Chinese, Indian Malaysians) plus Brunei and Singapore Malay readers; many are bilingual in English and follow K-content.

## 2. Register and address
- Malay has no verb honorifics; politeness lives in pronoun choice, titles and kinship terms used as "you".
- First person: saya (neutral, safe), aku (intimate; peers, family, inner monologue). Second person: awak (friendly neutral), kau/engkau (intimate; rude to strangers or elders), kamu (older to younger, teacher to pupil), anda (formal, ad-like), korang (casual plural, from "kamu orang"), kalian (plural, more formal/literary in Malaysia; confidence: medium).
- Creator to viewers: "korang" (casual) or "semua"/"kawan-kawan"; singular viewer "awak". Do not use "anda" for creator talk: it sounds like a commercial or a public notice.
- Mapping relationship cues from the context pack:
  - same-age close friends, siblings, partners -> aku/kau (if the pack marks very casual) or saya/awak (warm but neutral);
  - to an older close person -> "abang"/"bang" (older male), "kakak"/"kak" (older female) as "you"; speaker "saya", own name, or "adik";
  - to parents -> "mak/ayah" (or "ibu/abah") as "you", never kau/awak;
  - to elders, teachers, bosses, strangers -> title as "you": Encik, Puan, Cik, Cikgu, Pakcik, Makcik, Tuan; speaker "saya";
  - older to younger -> kamu, "adik", or the name.
- Lock one pronoun pair per speaker pair; record it in the notes. A saya<->aku switch signals a mood change (anger, new intimacy), so switch only when the intent shows it.

## 3. Pronouns, gender and number
- No grammatical gender: "dia" = he/she, "-nya" = his/her/its. Singular "they" -> "dia"; plural -> "mereka". Respectful third person for elders and the deceased: "beliau".
- Gender appears only in nouns: lelaki/perempuan, abang/kakak. If the English hides gender and the pack has none, keep "dia"; for kinship use age-only terms ("adik") and put it on the specialist's list.
- Number is optional ("kawan" = friend/friends). Reduplication (kawan-kawan) only when plurality matters; never after a numeral or quantifier (banyak, semua, beberapa).
- Subjects drop in casual speech ("Dah makan?" = "Have you eaten?"), but keep the pronoun when two people are in play.

## 4. English -> Malay contrasts (core)
1. **Indonesian leakage (false friends and spelling)**. LLM output for Malay drifts into Indonesian; Malaysians notice at once and some words are embarrassing. Examples:
   - "free (of charge)" -> "percuma" (Indonesian "gratis"; Indonesian "percuma" = in vain);
   - "car" -> "kereta" (Indonesian "mobil"; Indonesian "kereta" = train);
   - "need" -> "perlu" (Indonesian "butuh" is vulgar in Malay);
   - "fun" -> "seronok" or "best" (not Indonesian "seru/asyik");
   - "office" -> "pejabat" (Indonesian "kantor"); "toilet" -> "tandas"; "police" -> "polis" (Malay "polisi" = policy);
   - "easy" -> "senang/mudah" (Indonesian "gampang" is an insult, "bastard", in Malay; confidence: medium); "can" -> "boleh/dapat" (Malay "bisa" = venom);
   - "kid" -> "budak" (natural in Malay; Indonesian "budak" = slave); "cute" -> "comel" (Malay "lucu" = funny); "dizzy" -> "pening" (Malay "pusing" = turn/spin).
   - Spelling: tahu, mahu, beritahu (never tau, mau, beritau: Netflix forbids); kualiti, aktiviti, universiti (not -tas); "nggak/enggak/udah/banget/kok/dong/sih" are Indonesian.
   - Prevention: check doubtful words in prpm.dbp.gov.my; back-checker scans for the Indonesian words above.
2. **"you" forces a pronoun or title**. "Did you eat?" -> "Awak dah makan?" (peer) / "Mak dah makan?" (to mother) / "Encik dah makan?" (to a stranger). Prevention: section 2 mapping from the pack's relationship cues.
3. **"we" = kami vs kita**. "We're trying this today" -> "Hari ni kami nak cuba benda ni" (creators only) vs "Jom kita cuba" (with viewers). Prevention: decide inclusion from the intent field; "let's" -> "jom" (Malaysian), not Indonesian "yuk/ayo".
4. **Spoken short forms vs textbook Malay**. Full forms (tidak, hendak, sudah, sahaja, ini, itu) in casual talk sound like a news anchor. Short forms: tak, nak, dah, takkan, je, ni, tu. Example: "I don't wanna go" -> "Aku tak nak pergi", not "Saya tidak mahu pergi". Prevention: short forms when the pack's tone is casual; full forms for formal speakers, quoted signs, narration.
5. **Particles carry attitude**. English uses intonation, "right?", "just", "come on". Malay: lah (softening/insistence), kan (tag "right?"), pun (even/also), je (only/just), ke (yes-no question), kot (maybe), eh, weh. Examples: "Just eat it" -> "Makan je lah"; "It's good, right?" -> "Sedap, kan?"; "Are you serious?" -> "Serius ke?"; "Probably" -> "Kot". Prevention: at most one particle per clause; "-lah" attaches without space ("cubalah").
6. **"dari" vs "daripada"**. English "from/than" maps to two words: "dari" for place, time, direction; "daripada" for people, sources, comparison. "a gift from my mom" -> "hadiah daripada mak saya"; "bigger than me" -> "lagi besar daripada saya"; "from Seoul" -> "dari Seoul". Prevention: check every instance; a classic DBP error.
7. **Article, copula and "which" calques**. "It was a great day" -> "Hari tu memang best", not "Ia adalah sebuah hari yang hebat". "ia" for "it" is written-formal and stiff in speech; "yang mana" for relative "which" is an anglicism. Prevention: delete adalah/sebuah/ia/yang mana unless needed.
8. **Head-first noun phrases**. "Korean food" -> "makanan Korea"; "my best friend" -> "kawan baik aku"; "really spicy ramen" -> "ramen yang pedas gila". Prevention: reorder every noun phrase; intensifiers "sangat pedas" or "pedas gila/sangat".
9. **Aspect instead of tense**. "I've been to Seoul" -> "Saya pernah pergi Seoul"; "I'm eating" -> "Aku tengah makan" (Malaysian "tengah"; Indonesian "lagi"); "I'm gonna" -> "nak"/"akan". Prevention: add dah/pernah/tengah/nak only where time would be misread; avoid "telah" in speech.
10. **Adversative "kena" passive**. "got scolded / got caught / got dumped" -> "kena marah", "kena tangkap", "kena tinggal". "dimarahi" is stiff in casual speech; an active rewrite loses the "bad luck" nuance. Prevention: "kena" for unwanted events, "di-" for neutral passives.
11. **English code-mixing (bahasa rojak)**. Malaysian youth mix English freely: "best" (= great/fun), "confirm" (= definitely), "member" (= buddy), "serious", "okay". Use only when the pack's tone is casual, max one per line; keep DBP spelling for established loans (televisyen, aktiviti, "kandungan" for content, not Indonesian "konten").
12. **Kinship and age**. "my sister" -> "kakak saya" (older) / "adik perempuan saya" (younger). Use the pack's Korean age markers. Korean terms: follow the glossary; Malaysian K-fans commonly keep "oppa/unnie" (confidence: medium), otherwise "abang/kakak".
13. **Proper nouns, units, culture**. Names keep the English romanization; family name first for Korean names as in the source. Metric units. Korean school years: describe ("tahun kedua sekolah tinggi di Korea") or use Malaysian "Tingkatan" only if the pack confirms the same age (confidence: low). Korean money: "50,000 won"; no conversion to RM.

## 5. Idiom, humor, slang, profanity
- Translate the effect: "piece of cake" -> "senang je"; "I'm dead" (laughing) -> "gelak guling-guling" / "lawak gila" (confidence: medium); "No way!" -> "Biar betul!"; "Oh my God" -> "Ya Allah" (Muslim speaker), "Alamak" or "Ya Tuhan" (neutral); "Wow" -> "Wah".
- Never censor; match intensity (Netflix). Rough scale (confidence: low): mild "alamak", "aduh", "celaka"; medium "sial", "bodoh", "bangang"; strong "babi" (very strong in a Muslim-majority context), "bangsat"; extreme Hokkien-derived "pukimak". "Fuck" as intensifier -> "gila"/"sial"; as insult -> "bangsat".
- Keep as-is: OK, vlog, mukbang, like/subscribe, platform and brand names.

## 6. Sensitive terminology
- "3R" topics (race, religion, royalty) are legally sensitive in Malaysia; translate faithfully and flag, never soften.
- Religion: "God" -> "Tuhan" (neutral). Use of "Allah" by non-Muslims is legally contested in Malaysia; follow the speaker's religion from the pack and flag. Pork/alcohol: "daging babi", "arak/alkohol"; never omit.
- Ethnicity: "Melayu", "Cina", "India" are the neutral Malaysian terms (unlike Indonesia, "Cina" is not offensive). "Keling" is a slur. Netflix: capitalize "Hitam" for Black as a race.
- LGBTQ: same-sex relations are criminalized; neutral "gay", "lesbian", "biseksual", "transgender"; "mak nyah" is a community term for trans women; "pondan", "bapuk" are derogatory. Flag; do not decide publication.
- Disability: "orang kurang upaya (OKU)", not "cacat".

## 7. Typography and numbers
- Numbers (Netflix): one to nine spelled out ("dua kawan"), 10+ numerals; sentence-initial numbers spelled out. Thousands comma "4,000" (opposite of Indonesian). Decimal point "2.5 kg" (Malaysian convention, inferred; confidence: medium). Currency "RM50" (no space). "%" only when space is short, else "peratus".
- Time: "9.23 pagi", "9 pagi"; pagi/tengah hari/petang/malam. Dates: "8 November 2026"; days and months capitalized (Isnin, Januari).
- Quotes: curly “ ”, nested ‘ ’, no inner spaces. Ellipsis U+2026 "…". Dual speakers "- " per line. No italics for emphasis; film/book titles italic, song titles in quotes.
- Abbreviations: only En., Pn., Dr. and spoken short forms; never chat abbreviations (yg, dgn, "x" for tak).
- Clitics attached: rumahku, kawanmu, kerjanya, makanlah. "di"/"ke" as prepositions spaced ("di rumah", "ke sana"), as prefixes attached ("dimakan", "kedua"). "pun" spaced except fixed words (walaupun, meskipun).
- Lowercase "bahasa" in "bahasa Melayu"; "orang Korea".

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
    - bottom-heavy pyramid preferred; Malay words are long, so two words on the top line are acceptable
    - never separate a noun from its following modifier, a first name from a last name, a number from its unit, or tak/belum/dah/nak/tengah from the verb
    - break before "yang", "dan", "tapi", "sebab", "kalau" rather than after them
    - one speaker per line with "- "; each dual-speaker line a complete sentence
  source: https://partnerhelp.netflixstudios.com/hc/en-us/articles/115002675707-Malay-Timed-Text-Style-Guide
  confidence: high
```
- Space counting not stated by Netflix; counted for consistency with the English check (confidence: medium). Durations from Netflix general requirements via secondary summary (confidence: medium).
- Malay runs longer than English (affixes, yang-clauses). Shorten with tak/nak/dah/je/ni/tu, dropping recoverable pronouns and adalah/sebuah.

## 9. YouTube
- Language "Malay", code "ms" (BCP-47; matches language-config.md). Korean UI label expected "말레이어". Neither was checked in the Studio UI (confidence: medium). Do not pick a regional variant ("ms-MY") or Indonesian "id" unless the main agent decides. Encoding UTF-8; Rumi script needs only ASCII letters.

## 10. Quality red flags
- Indonesian words or spellings (4.1): tau, mau, nggak, udah, banget, gratis, mobil, kantor, butuh, bisa (= can), lagi (= -ing), -tas endings, "yuk", "konten".
- "anda" in creator talk; saya/aku or awak/kau switching for the same speaker without cause.
- Textbook full forms in casual speech, or dialect/heavy slang beyond the pack.
- dari/daripada errors; adalah/sebuah/ia/yang mana calques; English noun-phrase order.
- kami/kita wrong; kakak/adik guessed; profanity weakened or censored.
- Number format: decimal comma or thousands dot (Indonesian style).
- Back-checker and specialist double-check: Indonesian leakage, address pair, kami/kita, particles, numbers.

## 11. Default decisions for the language-specialist
- Register: spoken standard with tak/nak/dah/je; full forms for formal speakers.
- Address: viewers "korang" (casual) or "semua"; peers saya/awak, aku/kau only if the pack marks intimacy; elders by title + saya.
- "we": "kita" if the listener is included or invited; else "kami". "let's" -> "jom".
- Unknown gender: "dia", no gender added. Unknown sibling age: "adik-beradik" or restructure; flag.
- Malay vs Indonesian doubt: always the DBP Malaysian form.
- English loans: common Malaysian youth terms only in casual tone.
- Profanity: same tier as the English (section 5).

## 12. Confidence and limits
- Limits 42 / 2 / 17 and number, punctuation and spelling rules come from the Netflix Malay guide (confidence: high). Space counting and durations: medium.
- Decimal point (inferred from Malaysian usage, not stated in the guide): medium.
- YouTube Studio name/code and Korean label not verified in the UI.
- Native review recommended: profanity tiers (section 5, low); laughter idioms (section 5, medium); "gampang" and other false-friend sensitivities (4.1, medium); kalian vs korang (section 2, medium); oppa/unnie retention (4.12, medium); school-grade mapping (4.13, low); LGBTQ and "Allah" guidance (section 6, medium).
- DBP portal and Wiktionary false-friend appendices could not be fetched; the false-friend list relies on secondary sources and general linguistic knowledge.
