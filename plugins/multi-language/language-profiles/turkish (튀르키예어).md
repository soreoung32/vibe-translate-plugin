---
language: Turkish
language_ko: 튀르키예어
language_code: tr
profile_file: turkish (튀르키예어).md
rank_tier: 2
created: 2026-11-08
sources:
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/215342858-Turkish-Timed-Text-Style-Guide (Netflix Turkish guide: 42 chars, 2 lines, 17 CPS adult, hyphen without space for dual speakers, U+2026 ellipsis, period thousands / comma decimals, 1-9 spelled out, mandatory circumflex accents, sen/siz consistency, no censoring)
  - https://www.languagesunlimited.com/?p=17279 (Netflix general requirements summary: min 5/6 s, max 7 s per event)
  - https://www.searchapi.io/docs/parameters/youtube-transcripts/lang (third-party YouTube caption language list: tr = Turkish)
  - https://repository.upenn.edu/entities/publication/15fb5cb1-19c2-4013-8aa5-85c70dece463 (-DI direct vs -mIş indirect past, evidentiality)
  - https://dl1.cuni.cz/mod/resource/view.php?id=275875 (-mIş covers hearsay, inference, surprise)
  - https://dergipark.org.tr/en/download/article-file/913561 (sen/siz, power and solidarity in translating English "you")
  - https://bianet.org/haber/tdk-kurum-isimlerinde-kesme-isareti-kullanimini-kaldirdi-179087 (TDK 2016: no apostrophe on institution names; still on personal/place names and acronyms)
  - https://www.gazetebirlik.com/genel/mehmedim-nasil-yazilir-tdkye-gore-dogru-yazim-nedir-ozel-isimlere-ek-nasil-gelir/956805 (TDK: apostrophe before inflectional suffixes on proper nouns)
overall_confidence: medium
native_review_recommended: true
native_reviewed: false
---

# Turkish (튀르키예어): English -> Turkish translation profile

## 1. Target variety and audience
- Standard Turkish of Türkiye (İstanbul norm), Latin alphabet with ç ğ ı İ ö ş ü. Orthography follows TDK, except where the Netflix Turkish guide overrides it for readability (that guide says it takes precedence over TDK).
- Audience: viewers in Türkiye, Northern Cyprus and the diaspora (Germany, Netherlands). No dialect, no Azerbaijani forms. Young YouTube viewers are comfortable with casual internet Turkish and some English loanwords.

## 2. Register and address
- Creator-to-viewer default: **siz-plural to the audience** ("Merhaba arkadaşlar, bugün size…", verbs in -sınız/-ın) is the usual YouTube norm when addressing the whole audience; addressing one imagined viewer in **sen** is also common and friendlier. Pick one per video from the pack's tone and keep it (Netflix: keep sen/siz consistent).
- Between characters: **sen** for friends, siblings, partners, children, peers of similar age; **siz** for strangers, elders, teachers, bosses, service roles, first meetings.
- Map pack cues: clear age gap with warmth -> kinship title + siz ("Abla, siz de gelir misiniz?") or, in close families, sen with the title ("Abi, sen de gel"); formal/honorific level in the pack -> siz plus titles (Hocam, Hanım/Bey after the first name: "Ayşe Hanım"); intimacy/teasing -> sen. A switch in the original (e.g. moving from formal to casual) is kept and logged.
- Note: siz is both "you (plural)" and "you (polite singular)". English "you guys" -> siz/"siz" + "arkadaşlar"; never use sen for a group.

## 3. Pronouns, gender and number
- Pro-drop: person is on the verb (geldim = I came). Overt ben/sen/o only for contrast or emphasis. Possession is a suffix: "my mom" -> "annem", not "benim annem" (the latter adds emphasis).
- **No grammatical gender.** "o" = he/she/it; no gendered adjectives or verbs. English he/she can disambiguate two people; Turkish cannot. Where the English contrast matters, use names, "kız/oğlan", "adam/kadın", or the role.
- English singular "they" maps naturally onto "o" or a dropped subject: gender-neutral references are easy. The problem is the reverse: when English gender is the point ("she's a girl, not a boy"), make it lexical.
- Gendered/age-coded vocabulary English hides (see section 4.4): siblings, aunts/uncles, girlfriend vs female friend. Resolve from the intent file / decision log; if unknown use the neutral word (kardeş, sevgili, akraba) and put it on the specialist's list.
- After numerals and quantifiers nouns stay singular: "three friends" -> "üç arkadaş" (not "üç arkadaşlar"); "many people" -> "birçok insan".

## 4. English -> Turkish contrasts (core)
1. **you = sen / siz.** Cause: one English "you"; Turkish marks it on every verb, imperative and possessive. Example: "Did you eat?" -> "Yedin mi?" (sen) vs "Yediniz mi?" (siz). Prevention: decide per speaker pair (section 2) before translating; check every verb ending, imperative (gel / gelin / gelir misiniz) and possessive (-in / -iniz) in the block.
2. **Past tense evidentiality: -DI vs -mIş.** English simple past is silent; Turkish must choose witnessed/known (-DI) vs heard, inferred or surprised (-mIş). Example: "He broke up with her" -> "Ondan ayrıldı" (speaker knows it) vs "Ondan ayrılmış" (I heard / apparently). "Oh, you're tall!" -> "Ne kadar uzunmuşsun!" (surprise). Prevention: check the intent file for whether the speaker witnessed it, heard it, or is discovering it; "apparently / I heard / turns out / so you're…" -> -mIş.
3. **SOV order and pre-nominal participles.** English relative clauses become participles before the noun; the verb comes last. Example: "the guy I met yesterday" -> "dün tanıştığım adam"; "the thing that happened" -> "olan şey". Prevention: rebuild clauses, do not keep English order; when one English sentence spans two blocks, make each Turkish block carry its own block's content (Netflix: no ellipsis/dash for a sentence split across subtitles), restructure into two short sentences if the verb would otherwise move to the next block.
4. **Kinship words English leaves unmarked.** "brother" -> abi/ağabey (older) or erkek kardeş (younger); "sister" -> abla (older) or kız kardeş (younger); "aunt" -> teyze (mother's sister) / hala (father's sister) / yenge (uncle's wife); "uncle" -> dayı (mother's brother) / amca (father's brother) / enişte (aunt's husband). Prevention: look up age and side of family in the pack; if absent use "kardeşim", "akrabam" and flag.
5. **girlfriend / boyfriend / friend.** "kız arkadaş" is ambiguous (female friend or girlfriend); "sevgili" is unambiguous romantic partner. Example: "my girlfriend" -> "sevgilim"; "a friend of mine (female)" -> "bir arkadaşım". Prevention: use the intent file; never let a romantic meaning disappear or appear.
6. **Dotless ı / dotted i and diacritics.** Cause: AI or keyboard fallback to ASCII. Dropping the dot can change meaning or create obscenity: "sıkıldım" (I'm bored) vs "sikildim" (vulgar). Capitals: i -> İ, ı -> I ("İstanbul", "IŞIK"). Circumflex is mandatory in the Netflix guide: "hâlâ" (still) vs "hala" (paternal aunt), "kâr" (profit) vs "kar" (snow). Prevention: never output ASCII-folded Turkish; check every ı/i in capitalized words.
7. **Suffixes on proper nouns and loanwords: apostrophe + vowel harmony by pronunciation.** Example: "YouTube'a yükledim" (uploaded to YouTube), "Seul'de" (in Seoul), "Jimin'e", "BTS'in" (read bi-ti-es). Institution names take no apostrophe since TDK 2016; derivational suffixes and plural take none ("Koreli", "Türkçe"). Prevention: inflect by how the name is spoken, not spelled; keep Korean names in the glossary's romanization (K-pop fandom spellings such as "Jungkook" stay), do not re-spell them in Turkish phonetics.
8. **Clitics written separately: "de/da" (also/too) and question particle "mı/mi/mu/mü".** Example: "Ben de geldim" (I came too) vs "evde" (at home); "Geliyor musun?" (Are you coming?), not "Geliyormusun?". Prevention: check every de/da and mI for spacing and harmony; these are the most common written errors.
9. **Answering negative questions.** "Don't you like it?" -> "Sevmiyor musun?"; "Yes, I do" -> "Seviyorum ya" or "Hayır, seviyorum"; "Evet" would confirm the negative (confidence: medium). Prevention: prefer echoing the verb over bare evet/hayır.
10. **Discourse markers and fillers.** Literal "biliyorsun" for "you know" and "kelimenin tam anlamıyla" for "literally" sound dubbed and waste space. Use "hani", "yani", "şey", "falan", "resmen", "cidden", "ya" (softener/emphasis: "Yapma ya!"). Prevention: translate the function; drop when CPS requires it unless it carries attitude.
11. **False friends and "plaza" calques.** "sympathetic" -> "anlayışlı" (not "sempatik" = likeable); "actually" -> "aslında"; "realize" -> "fark etmek" (not "realize etmek"); "makes sense" -> "mantıklı" (not "anlam yapıyor"); "eventually" -> "sonunda"; "I'm excited" -> "heyecanlıyım" / "sabırsızlanıyorum"; "enjoy" -> "keyfini çıkarın" or drop. Prevention: reject English-verb + "etmek" hybrids unless the pack's creator uses them.
12. **Long agglutinated words vs 42-character lines.** One Turkish word can hold a whole English clause ("anlayamadığımızdan" = because we could not understand). Prevention: a line break can fall only between words, so choose shorter structures early; never hyphenate words across lines.
13. **Culture-specific references.** US holidays, school grades, units, tipping, "Thanksgiving", "prom" have no Turkish equivalent. Keep the name with a short generic hint ("mezuniyet balosu" for prom); convert miles/°F only if not plot-relevant (Netflix: SI units). Korean food and places: keep the glossary term ("kimchi", "tteokbokki").

## 5. Idiom, humor, slang, profanity
- Idioms: render the effect with a Turkish idiom ("piece of cake" -> "çocuk oyuncağı"; "spill the tea" -> "dedikoduyu patlat"). Puns: rebuild if possible, otherwise keep the point and flag.
- Slang for friends: "bro/dude" -> "kanka", "abi" (to a male, also among peers), "kızım" (girls among themselves); "babe" -> "aşkım". "Cringe" stays as loanword; "OK" -> "tamam".
- Exclamations: "Oh my god" -> "Aman Allah'ım", "Allah'ım", "Hadi ya", "Vay be" (Allah'ım is normal secular usage). 
- Profanity, by intensity (do not soften or strengthen; Netflix: do not censor): mild "kahretsin", "lanet olsun"; medium "siktir" alone, "hassiktir" (shock); strong "siktir git", "amına koyayım" (abbrev. "amk" is internet writing, avoid in subtitles unless the source abbreviates); very strong insults "orospu çocuğu". Intensity grading confidence: medium.
- Keep as-is: brand and platform names, "vlog", "podcast", "story" (Instagram), "like".

## 6. Sensitive terminology (flag, do not decide)
- LGBTİ+ (Turkish spelling uses dotted İ). "eşcinsel", "lezbiyen", "gey", "biseksüel", "trans" are standard; "ibne", "dönme" are slurs. "come out" -> "açılmak". The topic is politically sensitive in Türkiye; flag to the specialist, do not censor.
- Disability: "engelli" (preferred); "özürlü", "sakat" are outdated/offensive. Mental health: "psikolojik sorun", "depresyon"; "deli" is casual and can stigmatize.
- Religion: "Allah" is the everyday word for God; "Tanrı" is neutral/secular. Both are fine; follow the speaker's register.
- Politically/legally loaded: Kurdish identity terms, 1915 Armenian events (wording is legally sensitive, TCK 301), Cyprus naming, insults to the state or president (legal risk). Flag any such line; never decide publication.

## 7. Typography and numbers
- Dual speakers: hyphen without a space, one speaker per line: "-Geliyor musun?" / "-Geldim!" (Netflix Turkish guide).
- Ellipsis: single character … (U+2026), for pauses of 2 s or more, suspension, interruption. No ellipsis or dash when a sentence continues into the next subtitle. Never 4+ dots.
- Quotation marks: straight double "…" without inner spaces; single for nested. Leave final comma/period out of the quote; ? and ! stay inside.
- Numbers: 1-9 spelled out, 10+ as digits; thousands with period (10.000), decimals with comma (2,5). Time with period: 00.30, 14.30. Dates "17 Aralık", "17 Aralık'a kadar"; numeric dates DD.MM.YYYY (confidence: medium). Ordinals: "3." or "3'üncü", consistent per file.
- Percent sign precedes the number: "%50", suffix with apostrophe "%50'si" (TDK convention; confidence: medium).
- Currency: spell out or symbol consistently (Netflix); "dolar", "won", "TL".
- Capitalization: sentence case; months and days lower case unless a specific date; do not capitalize family address terms ("anne", "abla"). No italics for emphasis.
- Commas: comma after an initial vocative ("Ayşe, gel"), none for simple unambiguous sentences.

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
    - keep to one line unless it exceeds 42 characters
    - avoid one short word alone on either line
    - break after adverbs and postpositions (daha, göre, önce, için, dek) and after punctuation
    - do not separate a noun from its adjective or a verb from its auxiliary
    - do not separate a phrase from gibi, diye, benzeri
    - never hyphenate a word across lines
    - dual speakers one per line, each line a contained sentence
  source: https://partnerhelp.netflixstudios.com/hc/en-us/articles/215342858-Turkish-Timed-Text-Style-Guide (durations from https://www.languagesunlimited.com/?p=17279)
  confidence: high
```

## 9. YouTube
- Language: Turkish, code `tr` (third-party list of YouTube caption languages, searchapi.io; matches language-config). Single entry, no regional variants expected. Korean UI label likely 튀르키예어 or 터키어 (not verified). YouTube Studio label not verified directly from a YouTube page. Encoding UTF-8 (required for ç ğ ı İ ö ş ü â).

## 10. Quality red flags
- sen/siz mixed within one speaker pair or inside one block (verb vs possessive mismatch).
- -DI used where the speaker only heard or infers something, or -mIş used for the speaker's own experience.
- ASCII-folded letters (i for ı, s for ş, g for ğ), wrong capital I/İ, missing â in hâlâ/kâr.
- "de/da" and "mI" glued to the word; apostrophe missing on names or used on institution names.
- English word order, "benim annem"-type redundant pronouns, plural after numerals.
- "kız arkadaş" for a romantic partner where it could read as just a friend; older/younger sibling guessed without evidence.
- Calques: "realize etmek", "anlam yapıyor", "sempatik" for sympathetic, "biliyorsun" filler.
- Back-checker and specialist double-check: address form, evidential suffix vs intent, kinship choices, profanity intensity.

## 11. Default decisions for the language-specialist
- Audience address: follow the pack's tone; if unclear, siz-plural ("arkadaşlar") for the audience, sen between peers.
- Elders/strangers: siz; elder with warmth: kinship title + siz unless the pack shows family intimacy.
- Past events: -DI for the speaker's own experience, -mIş for hearsay, inference, discovery/surprise.
- Unknown sibling age: "kardeşim"; unknown family side: "akrabam" or the more common "teyze/amca" only if the pack gives the side; otherwise neutral and flag.
- Unknown romantic status: follow intent; if still unknown, "arkadaş" and intent_flag.
- Fillers: drop for CPS unless they carry attitude.

## 12. Confidence and limits
- Limits 42/2/17 and punctuation rules: Netflix Turkish guide fetched directly (high). Min/max duration from a secondary summary of Netflix general rules (medium).
- YouTube Studio label and Korean UI label not verified from a YouTube source (low).
- Native review recommended for: profanity intensity grading, answers to negative questions (item 4.9), audience-address default (siz vs sen on YouTube), slang choices (kanka, kızım), DD.MM.YYYY and "%50" conventions (confidence: medium, TDK not fetched directly).
