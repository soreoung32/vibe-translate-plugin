---
language: Filipino
language_ko: 필리핀어
language_code: fil
profile_file: filipino (필리핀어).md
rank_tier: 2
created: 2026-11-08
sources:
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/4480978897939 (Netflix Filipino Timed Text Style Guide: 42 chars x 2 lines, 17 CPS adult, English words, contractions, punctuation, numbers)
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617 (Netflix General Requirements: min 5/6 s, max 7 s per event)
  - https://en.wikipedia.org/wiki/Filipino_orthography (KWF Ortograpiyang Pambansa 2013, ng/nang, gitling)
  - https://en.wiktionary.org/wiki/Appendix:Tagalog_spellings (hyphen rules under the 2013 orthography)
  - https://journals.uvic.ca/index.php/WPLC/article/view/5039/1946 (po/ho and plural kayo as respect devices, Kess)
  - https://www.tagalognow.com/learn/po-and-opo-tagalog-respect/ (po/opo placement, learner-level)
  - https://usurj.journals.usask.ca/article/view/763 (Tagalog-English code-switching on Filipino TV)
  - https://gupea.ub.gu.se/handle/2077/70016 (Taglish in Philippine ads collected from YouTube: about half the words switched to English)
  - https://sonix.ai/how-to-create-tagalog-subtitles (third-party: YouTube Studio "Tagalog" option)
  - https://emby.media/community/topic/137741-fil-not-marked-for-filipinotagalog-subtitle (fil vs tl/tgl codes, user forum)
overall_confidence: medium
native_review_recommended: true
native_reviewed: false
---

# Filipino (필리핀어): English -> Filipino translation profile

## 1. Target variety and audience
- Filipino (Tagalog-based standard, Metro Manila usage), Latin script, KWF 2013 spelling. Audience: Philippines (nationwide; many viewers' first language is Cebuano, Ilocano, Hiligaynon etc., but all read Filipino) and the overseas Filipino diaspora. Nearly all viewers also read English.
- **Taglish decision: moderate, "everyday-Manila" Taglish.**
  - Grammar is always Tagalog: affixes, focus, particles, linkers, word order.
  - Keep English content words that Filipinos actually say in casual speech (tech, internet, school, work, food, emotions): "mag-post", "i-share", "na-stress", "crush", "vlog", "deadline", "okay", "actually", "sorry".
  - Do not replace such words with purist or "malalim" (deep) Tagalog ("salumpuwit" for chair, "pantablay" for charger): it sounds archaic or comic.
  - Do not write whole English sentences except fixed exclamations that Filipinos say in English ("Oh my God", "Thank you so much", "Congrats").
  - Reasons: Netflix's Filipino guide says modern content keeps common English words, does not replace them with formal or archaic Filipino, and does not respell them ("okay", "computer", not "okey", "kompyuter"). Code-switching is the unmarked norm in Filipino TV and YouTube talk (usask study; Gothenburg study found about half the words switched in YouTube ads). But a track that is mostly English adds nothing for viewers who chose Filipino.

## 2. Register and address
- Default creator-to-viewer: casual, warm, "kayo/tayo" to the audience as a group; "ka/ikaw" for one viewer addressed directly ("Ikaw, ano'ng masasabi mo?").
- Respect system (not T/V conjugation; verbs do not change):
  - Particle **po** (softer **ho**) and **opo** "yes" mark respect to elders, strangers, customers and superiors.
  - Plural **kayo/ninyo/inyo** used for ONE respected person instead of ikaw/ka/mo (Kess). The rarer **sila** for a very high-status addressee is too formal for vlogs.
- Map context-pack cues:
  - Speaker addressing someone older, parents, in-laws, teachers, a boss, or service staff -> po + kayo.
  - Peers, younger people, partners, close friends -> no po, ikaw/ka.
  - Teasing between close friends that uses exaggerated politeness -> keep the po as irony and log it.
  - Intimate but hierarchical (older sibling, close aunt) -> usually po/ho drops but the kinship title stays ("Ate, tulungan mo 'ko").
- Fix one choice per speaker pair for the whole video. "Po" without "kayo" (e.g., "Salamat po") is normal; "kayo" for one person without po is mid-level respect.

## 3. Pronouns, gender and number
- **siya/niya/kaniya** is gender-neutral: English he/she disappears. When the gender carries meaning (joke, identity, two people of different sexes in one sentence), add a noun: "'yung babae", "'yung lalaki", "si Ate", "boyfriend niya".
- Singular "they" -> siya (no problem). Plural "they" -> sila.
- Nouns and adjectives do not agree in gender, except Spanish loans (doktor/doktora, Pilipino/Pilipina, tito/tita, amigo/amiga). Resolve gender of these from the intent file; if unknown use the unmarked form or a neutral word (kaibigan, kamag-anak) and put it on the specialist's list.
- Pro-drop is limited: pronouns are normally expressed, but as clitics in 2nd position ("Nakita ko siya kahapon").

## 4. English -> Filipino contrasts (core)
1. **Inclusive "tayo" vs exclusive "kami"**. English "we" does not say whether the listener is included. Example: "We're going to try this today" -> "Susubukan natin 'to ngayon" (with viewers) vs "Susubukan namin 'to" (me and my team, viewers excluded). Prevention: check the intent file for who "we" includes; "let's" to viewers is always tayo/natin.
2. **Focus (voice) and definiteness**. English active voice does not decide which argument is the trigger. "I ate the cake" -> "Kinain ko 'yung cake" (object focus, definite); "I ate cake" -> "Kumain ako ng cake" (actor focus, indefinite). Prevention: definite/known object -> object focus; generic object -> actor focus. Over-using actor focus with a definite object is a top AI error.
3. **Aspect, not tense**. Verbs mark completed / ongoing / contemplated, not past/present. "I just ate" -> "Kakakain ko lang"; "I was going to call you" -> "Tatawagan sana kita"; "I've been watching it" -> "Pinapanood ko na 'yon". Prevention: translate what the action's status is, and use "sana" for unrealized plans, "kaka-…lang" for "just".
4. **Enclitic particles carry the tone**. English uses intonation or "oh / just / already / still / actually / so" where Filipino uses na, pa, lang, naman, nga, kasi, pala, din/rin, daw/raw, ba. "Oh, you're here" -> "Nandito ka pala" (surprise = pala); "It's fine, really" -> "Okay lang naman". Prevention: add the particle that the intent implies; never stack 3+ in one clause; place them after the first word of the clause.
5. **Calqued "ay" inversion and "isang"**. English SVO copied gives "Ako ay pagod" and "Mayroon akong isang kaibigan na…", which read like a textbook. Natural: "Pagod ako", "May kaibigan ako na…". Prevention: predicate first; "ay" only in formal narration; drop "isang" unless "one" is meant.
6. **ng vs nang, linker na/-ng**. AI and many writers confuse them. "Tumakbo siya nang mabilis" (adverbial nang), "Kumain ng kanin" (marker ng), "mabilis na tumakbo", "magandang araw". Also "nang" = "when/so that". Prevention: back-checker checks every ng/nang (KWF rules).
7. **Affix + English root spelling**. English verbs take Tagalog affixes with a hyphen and keep their English spelling: "mag-post", "i-share", "nag-text", "na-stress"; progressive reduplication copies the first syllable: "nagpo-post", "nagsha-share" (spelling of reduplicated English syllables varies; confidence: low). Prevention: do not respell the root ("mag-pos" is wrong); never break the line at this hyphen.
8. **Kinship and address terms**. English "my sister/brother" hides relative age: "ate ko" (older sister), "kuya ko" (older brother), "bunso"/"nakababatang kapatid" (younger). "Dude/man/bro/girl" in address -> "pre/pare", "bes", "sis", "mars", "girl" (keep English where natural). Prevention: take relative age from the context pack; capitalize titles before a name or in direct address ("Ate Liza", "Kuya, tara"), lowercase generically (Netflix).
9. **"mga" plural and approximation**. English plural -s is obligatory; "mga" is optional when number is clear and must not follow a numeral ("tatlong aso", not "tatlong mga aso"). "mga" before a number = "about": "mga tatlong oras" = "about three hours". Prevention: add mga only when plurality matters.
10. **Philippine-English false friends**. English words have local meanings that can mislead: "salvage" (extrajudicial killing in PH press), "for a while" (= "please hold" on the phone), "libre" (= free of charge AND "my treat": "Libre kita" = "It's on me"), "nakakahiya" covers embarrassed / shy / "I'd hate to impose". Prevention: choose the Filipino word for the intended speech act ("I'm embarrassed" vs "I don't want to bother you").
11. **Apology and thanks pragmatics**. "I'm sorry" for empathy (not fault) -> "Nakakalungkot naman" or "Sorry to hear that", not "Patawad" (heavy, religious/formal). "Excuse me" to pass -> "Makikiraan po"; to interrupt -> "Excuse me po". Prevention: follow speech act in the intent file.
12. **Length and contractions**. Filipino usually runs longer than English (affixes, markers ng/sa/ang, linkers) (estimate; confidence: medium). Shorten with standard contractions allowed by Netflix: 'yon, 'to, 'di, 'wag, 'pag, sa 'yo, sa 'kin, do'n, pa'no, n'yo. Do not use chat spellings "yun", "sayo", "nalang", "parin"; write "na lang", "pa rin".
13. **Proper nouns**. No transliteration: Latin-script names stay as written, diacritics kept. East Asian names: surname first; Korean given names hyphenated, Chinese given names spaced (Netflix). Brand, platform and app names unchanged. Spanish-origin respellings (impormasyon, espesyal) are fine for words not kept in English.
14. **Culture-specific references**. US-centred references ("Thanksgiving", "Black Friday", "prom") are mostly understood; keep them. Food or holiday references unknown in PH: keep the name and let context carry it; do not replace with Filipino equivalents (Noche Buena etc.) unless the intent file asks.

## 5. Idiom, humor, slang, profanity
- Idioms: render the effect ("piece of cake" -> "Ang dali lang!", "break a leg" -> "Galingan mo!"). Puns: rebuild with a Taglish pun if possible; otherwise keep the point and flag.
- Slang: everyday, non-faddish ("grabe", "sobra", "ang kulit", "lodi", "petmalu" is dated; avoid short-lived TikTok slang unless the English is itself slangy).
- Profanity by intensity: "damn/crap" -> "naku", "bwisit", "shet"; "shit" -> "shit" or "tae"; "fuck"/"what the fuck" -> "putangina"/"tangina", "anak ng…"; "asshole" -> "gago". Keep intensity identical; "putangina" is strong. "Diyos ko"/"Hala" for "Oh my God" (mild).
- Keep as is: OK, vlog, content, subscribe, like, comment, link sa description, crush, cute, online, deadline.

## 6. Sensitive terminology (flag, never decide publication)
- LGBTQ+: "bakla" can be self-identification or a slur depending on tone; "tomboy"/"tibo" can be derogatory; "lesbian", "gay", "bisexual", "trans" in English are the safe defaults. "Come out" -> "nag-come out". Follow the pack's glossary.
- Ethnic: "Intsik" is often heard as derogatory (use "Chinese"/"Tsino"); "Ita/Negrito" outdated (use "Aeta/Agta"). "Moro" is political identity (Bangsamoro), not a neutral synonym for "Muslim".
- Disability and mental health: avoid "abnormal", "baliw", "may sayad" for people; prefer "may kapansanan", "may mental health condition".
- Politics: "West Philippine Sea" vs "South China Sea" is loaded; follow the English and flag.
- Religion: majority Catholic; casual "Diyos ko" is fine, mocking saints or the Santo Niño is sensitive.

## 7. Typography and numbers
- Two speakers: hyphen without a space at line start ("-Saan ka?"), one speaker per line (Netflix Filipino).
- Ellipsis: single character "…". Interruption: em dash "—". Quotes: double " ", single inside.
- Numbers: Netflix spells out 1-10 and uses digits above 10, with exceptions for space; in subtitles use digits for times, prices, ages and scores. Ordinals in modern speech: "pang-" ("pangalawa", "pang-10"), not "ika-" (Netflix).
- Times keep spoken format; Spanish clock words ("alas-tres") are natural for "three o'clock".
- Decimal point, thousands comma (1,500) (confidence: medium). Peso sign ₱; do not convert currency (Netflix). Metric units, except height/weight in feet/pounds (Netflix).
- Capitalization like English; months/days capitalized (Enero, Lunes). Acronyms without periods.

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
    - keep one line when it fits; when two, bottom-heavy (shorter top line), no one- or two-word top line
    - never break inside an affix-hyphen word (mag-post, pang-10, i-share)
    - never start a line with an enclitic particle (po, na, pa, lang, naman, ba, din/rin, daw/raw)
    - keep markers ang/ng/sa/si/ni/kay and linkers na/-ng with the following word
    - break before conjunctions (pero, kasi, kaya, at) or after punctuation
  source: https://partnerhelp.netflixstudios.com/hc/en-us/articles/4480978897939
  confidence: high
```
(Duration values from https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617. Particle and marker break rules are derived from grammar; confidence: medium.)

## 9. YouTube
- Code: **fil** (Filipino). YouTube Studio's subtitle language list reportedly also has "Tagalog" (third-party guide, sonix.ai); a separate "Tagalog" entry would use tl. Not verified directly in YouTube Studio in this session.
- Recommendation: choose "Filipino" if listed; if only "Tagalog" appears, use it (same written language). Korean UI label (likely "필리핀어"): unverified.
- Encoding UTF-8 (needed for ₱, ñ, "…", "—").

## 10. Quality red flags
- kami/tayo errors with viewers; po missing to elders or present between peers without irony.
- "Ako ay…" inversion, "isang" for every "a", word-for-word English order.
- Actor focus with definite objects; wrong aspect ("Kumain ako" for "I'm going to eat").
- ng/nang and din/rin, daw/raw errors (rin/raw after vowels and w/y; din/daw after consonants).
- Purist Tagalog for common English words, or the reverse: whole English sentences.
- Respelled English roots ("mag-pos", "nag-teks"), chat spellings ("yun", "sayo", "nalang").
- Lost gender where English he/she mattered; wrong ate/kuya/bunso relative age.
- Profanity softened ("tangina" -> "naku") or strengthened.
- Back-checker and specialist must check: inclusive/exclusive we, po/kayo consistency, focus vs definiteness, particle choice versus intended emotion.

## 11. Default decisions for the language-specialist
- Taglish: Tagalog grammar + everyday English content words (section 1). If unsure, choose the form a Manila vlogger would say aloud.
- Address: viewers -> kayo/tayo, no po (unless the creator is visibly deferential); elders/strangers/service -> po + kayo; peers -> ikaw/ka.
- "We" ambiguous: viewers included -> tayo; speaker's group only -> kami; still unknown -> kami and flag.
- Unknown gender of a noun that needs it: neutral word (kaibigan, partner); flag.
- Particles: add one only when the intent's emotion needs it; drop for CPS before dropping content.
- Numbers, currency, contractions: section 7 and item 12.

## 12. Confidence and limits
- Limits 42/2/17 and Netflix punctuation/number rules: high (Netflix Filipino guide fetched 2026-11-08). Durations 0.833/7 s: high (Netflix general).
- YouTube Studio label (Filipino vs Tagalog, fil vs tl) and Korean UI label: unverified (confidence: low).
- Reduplicated English-root spelling ("nagpo-post" vs "nagpopost"), decimal/thousand separators, slang freshness and profanity mapping: confidence medium-low; native review recommended.
- Sensitive-term guidance (bakla, tomboy, Intsik, Moro): confidence medium; native review recommended.
- Taglish level is a profile decision based on the sources above, not an official standard; native review of a sample is recommended.
