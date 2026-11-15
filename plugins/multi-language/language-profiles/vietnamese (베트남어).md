---
language: Vietnamese
language_ko: 베트남어
language_code: vi
profile_file: vietnamese (베트남어).md
rank_tier: (see multi-language-reference/language-config.md)
created: 2026-11-08
sources:
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/220447048-Vietnamese-Timed-Text-Style-Guide (Netflix Vietnamese guide: 42 chars/line, 2 lines, 17 CPS adult, numbers, quotes, ellipsis, dashes, names, acronyms, profanity)
  - https://backlothelp.netflix.com/hc/en-us/articles/215758617 (Netflix general requirements: min/max event duration)
  - https://www.languagesunlimited.com/?p=17279 (secondary summary of Netflix general limits: 5/6 s minimum, 7 s maximum)
  - https://en.wikipedia.org/wiki/Vietnamese_pronouns (kinship-term address system)
  - https://vietnamesetypography.com/tone-marks/ (tone-mark placement, old vs new style)
overall_confidence: medium
native_review_recommended: true
native_reviewed: false
---

# Vietnamese (베트남어): English -> Vietnamese translation profile

## 1. Target variety and audience
- Standard Vietnamese, Latin script (chữ Quốc ngữ) with full diacritics, northern (Hà Nội) orthography and vocabulary as the base, per language-config.md.
- Audience: viewers in Vietnam (north and south; Hồ Chí Minh City is a large share) and overseas Vietnamese. Avoid strongly regional words when a neutral word exists (section 4, item 11).

## 2. Register and address
- Vietnamese has no neutral "I/you". Each speaker pair needs a self-term and an other-term, mostly kinship words chosen by relative age, sex and closeness (anh, chị, em, cô, chú, bác, ông, bà, con, cháu).
- Creator-to-viewer default: self "mình", viewers "các bạn" or "mọi người". Friendly, not stiff. "Tôi" to viewers sounds like a news presenter or a formal talk; use it only if the context pack marks a formal, lecture or professional tone.
- Mapping context-pack cues:
  - Older male / older female peer -> anh / chị; speaker calls self "em".
  - Parent-age adult -> cô (woman), chú (man, younger than one's father) or bác (older than one's parents); speaker -> "cháu" or "con" (if family-like).
  - Grandparent-age -> ông / bà; speaker -> cháu or con.
  - Same-age close friends -> mình/bạn (neutral), tớ/cậu (warm, northern-flavoured, youthful), tao/mày (very intimate or hostile; only if the pack shows rough banter or anger).
  - Romantic partners -> anh/em (male partner = anh, by convention even if age-equal; same-sex couples: follow the pack, otherwise older = anh/chị).
  - Strangers, service, workplace -> anh/chị with politeness particle "ạ" when speaking upward.
- Fix one pair per relationship and keep it for the whole video. A deliberate switch (e.g. friend -> "tao/mày" in a fight) must follow a switch in the original and be logged.
- Politeness also rides on particles and response words: "dạ", "vâng" (northern) / "dạ" (southern) for "yes" upward; "ạ" at sentence end to elders.

## 3. Pronouns, gender and number
- Third person: "anh ấy / chị ấy / cô ấy / em ấy / ông ấy / bà ấy" encode age and sex; "nó" is for children, animals, things or contempt. "Họ" = they (plural). English "he/she" thus also needs relative age.
- Nouns and adjectives do not inflect for gender; gender surfaces only in address terms and words like trai/gái (em trai = younger brother).
- Subjects are often dropped in casual speech once clear ("Ăn chưa?" "Rồi.").
- Singular "they" / unknown gender: use "người đó", "người ấy", "bạn ấy" (age-neutral among peers), or restructure. If age/sex is needed for the address term and the pack does not give it, use the neutral form and put it on the specialist's list.

## 4. English -> Vietnamese contrasts (core)
1. **"You/I" require a kinship pair.** Cause: English "you" hides age and intimacy. Example: "Can you help me?" -> "Anh giúp em được không?" (to older man) vs "Cậu giúp tớ được không?" (to friend). Wrong pick = rude or comic. Prevention: section 2 mapping; check intent file and decision log for ages and relationships.
2. **Sentence-final particles carry tone.** English uses intonation; Vietnamese uses nhé, nha, à, ư, hả, đấy, mà, chứ, cơ, thôi, luôn. Example: "See you tomorrow!" -> "Mai gặp nhé!" (friendly); without "nhé" it reads curt. "It's fine, really" -> "Không sao mà" ("mà" = reassuring insistence). Prevention: add the particle that matches the pack's emotion level; default northern "nhé" over southern "nha" (confidence: low).
3. **Dummy "it/there" calques.** Example: "It's raining" -> "Trời mưa", not "Nó đang mưa"; "It's hard to say" -> "Khó nói lắm", not "Nó khó để nói". Prevention: never render dummy "it" as "nó".
4. **Over-marking tense.** Verbs do not inflect; đã/đang/sẽ/vừa/rồi are optional. Example: "I went there yesterday" -> "Hôm qua mình đi đến đó", not "Hôm qua mình đã đi đến đó" every time. Prevention: let time words carry time; use "rồi" for completion ("Mình ăn rồi" = I've eaten).
5. **Passive: bị vs được.** English passive is neutral; Vietnamese marks it adverse (bị) or beneficial (được). Example: "I got dumped" -> "Mình bị đá"; "I got invited" -> "Mình được mời". "bởi" agent phrases sound like a textbook. Prevention: decide good vs bad for the speaker from the intent file; prefer active voice.
6. **Plural and classifiers.** English "-s" has no counterpart; numbers need classifiers (hai con mèo, ba cái áo, một người bạn). Example: "My friends came" -> "Bạn mình đến", not always "Những người bạn của mình". Prevention: add các/những only when plurality matters.
7. **Questions without inversion.** Yes/no: "có ... không", "... chưa" (yet), "... à/hả" (confirmation). Example: "Did you eat?" -> "Ăn chưa?"; "Really?" -> "Thật á?"; "You know?" -> "Biết không?". Prevention: never translate "Do/Did" literally.
8. **Kinship vocabulary is more specific.** "aunt" = cô/dì/bác/thím/mợ (paternal vs maternal, older vs younger); "brother" = anh trai / em trai; "cousin" = anh/chị/em họ. Prevention: get side and age from the pack; if unknown, use the neutral "người thân" or "họ hàng", or flag.
9. **Head-first modifiers and "của" overuse.** Example: "my best friend's mom" -> "mẹ đứa bạn thân mình"; chained "của" ("mẹ của bạn thân nhất của mình") is translationese. Prevention: drop "của" where possession is clear.
10. **Sino-Vietnamese vs native words shift register.** Example: "died" -> "mất" (respectful) / "chết" (plain) / "tử vong" (news); "parents" -> "bố mẹ" (speech) vs "phụ huynh" (school/official). Prevention: in casual speech prefer native words; match the pack's tone.
11. **North/south vocabulary.** bát/chén (bowl), lợn/heo (pig), ngô/bắp (corn), bố mẹ/ba má, "không" (both) vs "hông" (southern speech). Prevention: use northern standard; avoid hard southern forms unless the speaker is characterised that way.
12. **Proper nouns and transliteration.** Keep Latin-script names in their source spelling; Korean names in standard romanization in original order (Kim Min-ji), not Sino-Vietnamese readings; countries use Vietnamese names: Hàn Quốc (Korea), Nhật Bản, Mỹ, Trung Quốc; Seoul stays "Seoul". Chinese people/places conventionally take Sino-Vietnamese readings (Tập Cận Bình, Bắc Kinh). Keep diacritics in Vietnamese names (source: Netflix guide).
13. **False friends and calques.** "make sense" -> "hợp lý" / "nghe có lý" (not "tạo ra ý nghĩa"); "literally" as intensifier -> "thật sự", "đúng là" (not "theo nghĩa đen"); "I'm good" (decline) -> "Thôi, khỏi" (not "Tôi tốt"); "Have a good day" -> "Chúc một ngày vui vẻ". 
14. **Culture-specific references.** US holidays, school grades, tipping, units: localize only if the pack's intent requires it; otherwise keep and gloss briefly (e.g. "Lễ Tạ ơn" for Thanksgiving). Convert to metric (Netflix guide).

## 5. Idiom, humor, slang, profanity
- Idioms: render the effect, using a Vietnamese idiom when one fits ("piece of cake" -> "dễ như ăn kẹo"); do not stack thành ngữ, which sounds old-fashioned.
- Puns: rebuild with Vietnamese wordplay only if the specialist offers one; else keep the point and flag.
- Profanity: match severity (Netflix guide). Mild: "chết tiệt", "trời ơi", "vãi" (slang intensifier). Strong: "mẹ kiếp", "đm"/"địt mẹ" (very strong vulgar). Do not soften or harden.
- Youth slang (e.g. "xịn xò", "chill", "khum") ages fast; use only if the pack's tone is youth/internet and flag (confidence: low).
- Keep as-is: OK, vlog, YouTube, like, subscribe ("đăng ký" is also common), livestream, idol, fan, brand names.
- Never use teen-code shorthand ("ko", "j", "đc", "dc") in subtitles.

## 6. Sensitive terminology (flag, never decide publication)
- LGBTQ+: "đồng tính", "đồng tính nữ" (lesbian), "song tính", "người chuyển giới", "LGBT"; "come out" -> "công khai". Derogatory: "bê đê/pê đê", "ô môi", "bóng" (avoid unless quoting an insult the source uses).
- Disability: "người khuyết tật" (not "tàn tật", "tàn phế"). Ethnic minorities: "dân tộc thiểu số"; "mọi" is a slur.
- Politics (legally sensitive in Vietnam): South China Sea -> "Biển Đông" in Vietnam; Paracel/Spratly -> "Hoàng Sa / Trường Sa"; 1975 framing ("giải phóng" vs "sự sụp đổ của Sài Gòn") splits domestic and diaspora audiences; Vietnam War -> "chiến tranh Việt Nam" (neutral). Flag every instance.
- Death and illness: "mất", "qua đời" are respectful for a loved one; "ung thư" fine; mental health: "trầm cảm", "rối loạn lo âu".

## 7. Typography and numbers
- Diacritics are mandatory on every syllable; missing or wrong tone marks change meaning (ma / má / mà / mả / mã / mạ). Use precomposed Unicode (NFC).
- Tone-mark placement: pick one style per file, default new style on the main vowel ("hoà", "thuý") or old style ("hòa", "thúy"); never mix (confidence: low, see section 12).
- Numbers (Netflix): one to ten spelled out (một, hai...), above ten as digits; sentence-initial numbers spelled out; may bend for space/CPS. Decimal comma (2,5), thousands period (1.000 đồng). Scores and times in digits.
- Dates: day/month/year ("8/11/2026", "ngày 8 tháng 11"). Time: "3 giờ chiều" or "15h"/"15:00". Currency: "đồng"/"VNĐ"; "USD" or "đô" for dollars.
- Quotes: straight double " " without inner spaces, single ' ' nested; periods and commas outside closing quote (Netflix).
- Ellipsis: single character … (U+2026). Two speakers: "- " at the start of each line.
- No space before . , ? ! : ; Space after them.
- Capitalization: sentence case; each syllable of a personal or place name capitalized (Nguyễn Văn An, Hà Nội). Acronyms without periods (HLV, THPT).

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
    - one line unless it exceeds 42 characters
    - prefer bottom-heavy pyramid, but never leave only one or two syllables on the top line
    - break at clause or phrase boundaries; never split a classifier from its noun, a number from its classifier, or a kinship term from the name it precedes (anh Minh)
    - do not split a multi-syllable word (e.g. Việt / Nam, Hàn / Quốc) across lines
    - count characters after NFC normalization (a letter with diacritics = 1 character)
  source: https://partnerhelp.netflixstudios.com/hc/en-us/articles/220447048-Vietnamese-Timed-Text-Style-Guide
  confidence: high
```
- Durations (0.833 s / 7 s) come from Netflix general requirements via a secondary summary (confidence: medium); reference only.

## 9. YouTube
- YouTube Studio language: Vietnamese (vi). Not verified against a YouTube help page in this session; "vi" is the ISO 639-1 code and the code given in language-config.md. Korean UI label (베트남어) not verified. No regional variants expected. UTF-8, NFC-normalized text.

## 10. Quality red flags
- Wrong or inconsistent address pair (tôi/bạn everywhere; em addressing an obviously younger person; pair switching mid-video).
- "Nó" for dummy "it"; "đã" on every past verb; "bởi" passives; "của" chains; "những" on every plural.
- Missing particles making lines curt, or particle overload ("nhé nha ạ" together).
- Missing/decomposed diacritics, mixed tone-mark styles, teen-code shorthand.
- Southern and northern words mixed in one speaker; "phụ huynh"-type Sino words in casual talk.
- Korean names given Sino-Vietnamese readings; English capitalization in titles.
- Back-checker and specialist must check: address pairs against the pack, bị/được polarity, profanity strength, political terms.

## 11. Default decisions for the language-specialist
- Creator -> viewers: mình / các bạn (or mọi người). Peers: mình/bạn; tớ/cậu only if the pack shows warm youthful closeness.
- Unknown relative age between two adults: anh/chị for the addressee, em for self if the speaker sounds deferential; otherwise mình/bạn. Flag.
- Unknown sex: "bạn ấy", "người đó", restructure; flag if an address term is required.
- Passive: decide bị/được from the speaker's intent; if neutral, rewrite actively.
- Vocabulary: northern standard; if a southern word is the only natural choice, use it and flag.
- Numbers, tone-mark style: section 7 defaults. Filler ("like", "you know"): drop when CPS requires; otherwise "kiểu", "kiểu như", "biết không".

## 12. Confidence and limits
- Limits 42/2/17 confirmed from the Netflix Vietnamese guide (high). Durations from a secondary summary (medium).
- Low confidence, native review needed: nhé vs nha default; tone-mark style default (official school rules vs common practice); youth slang list; partner address in same-sex couples; profanity scale.
- YouTube Studio name/code and Korean UI label not verified from YouTube.
- Kinship mapping drawn from Wikipedia and learner sources, not an academic grammar.
