---
language: Traditional Chinese
language_ko: 중국어 번체
language_code: zh-TW
profile_file: traditional-chinese (중국어 번체).md
rank_tier: 1
created: 2026-11-08
sources:
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/215994807-Traditional-Chinese-Timed-Text-Style-Guide (Netflix Chinese (Traditional) guide, formerly titled "Traditional Chinese (Taiwan)": 16 chars/line, 2 lines, 9 CPS adult, 「」『』, no periods, no comma at line end, half-width Arabic numerals, no interpunct in names, 他/她/牠/祂/它, avoid Hokkien, never censor; references MOE dictionary and NAER terminology database)
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements (Netflix general: min 5/6 s, max 7 s per event)
  - https://language.moe.gov.tw/001/Upload/FILES/SITE_CONTENT/M0001/HAU/Revised_Handbook_of_Punctuation.pdf (Taiwan Ministry of Education, Revised Handbook of Punctuation: horizontal quotes 「」『』)
  - https://languagecrush.com/forum/t/3508 (third-party report: YouTube caption track zh-TW labeled "Chinese (Taiwan)")
  - https://www.searchapi.io/docs/parameters/youtube-transcripts/lang (third-party YouTube caption language list: zh-TW Chinese (Taiwan), zh-Hant Chinese (Traditional))
overall_confidence: medium
native_review_recommended: true
native_reviewed: false
---

# Traditional Chinese (중국어 번체): English -> Traditional Chinese translation profile

## 1. Target variety and audience
- Taiwan Mandarin (國語/華語) in Traditional characters, Taiwan Ministry of Education (MOE) standard character forms and Taiwan vocabulary. Not Hong Kong (no Cantonese written forms such as 嘅/咗/唔; HK form 裏 -> Taiwan 裡, 綫 -> 線, 着 -> 著).
- YouTube is the main video platform in Taiwan; viewers are Taiwanese of all ages plus HK, Macau and overseas Chinese who read Traditional. Netflix asks for language understood "across Traditional Chinese markets", so heavy Hokkien is avoided (see 5).
- Must stay distinct from the Simplified Chinese (중국어 간체) profile: different script, vocabulary, punctuation (commas kept, 「」), number style and name transliterations.

## 2. Register and address
- 你 (default, Netflix: gender-neutral 你 unless a show guide says otherwise) vs 您 (respect). In Taiwan 您 is common in service, written notices and toward elders; creator -> viewers uses 大家 / 你們 / 各位 (各位 is warm-polite, frequent in Taiwanese YouTube openings: 哈囉大家好). 您 to viewers sounds like a shop announcement.
- 妳 (feminine "you") is widespread in Taiwanese informal writing but Netflix uses 你. Default 你; use 妳 only if the decision log records it (confidence: medium).
- Register lives in particles and word choice: Taiwanese casual speech is particle-rich (啦, 喔, 耶, 欸, 嘛, 吧, 齁). Lines without them sound like a news anchor.
- Mapping context-pack relationship cues: senior/junior at school or work -> 學長/學姊 (very natural in Taiwan); elders -> 您 + 阿姨/叔叔/伯伯 or 老師; shop owner -> 老闆/老闆娘; peers and intimates -> 你 + name, nickname, 哥/姊 or 寶貝. Fix per speaker -> listener pair; switch only where the pack logs it (e.g. mock-polite 您).

## 3. Pronouns, gender and number
- Written third person must choose: 他 (male/default), 她 (female), 牠 (animal: Taiwan usage, Netflix lists it; PRC uses 它), 它 (thing), 祂 (deity). Second person to God: 祢.
- English singular "they": no standard form. Use the name or role noun, or drop the pronoun. "TA" or 他們 for one person is non-standard (confidence: low); only if the pack marks the person non-binary, and add to the specialist's question list.
- 們 only on pronouns and human nouns (朋友們); never on objects. No agreement on verbs/adjectives; subjects 我/你 are routinely dropped when clear.

## 4. English -> Traditional Chinese contrasts (core)
1. **Script contamination from Simplified-first generation.** Models often think in Simplified and convert; one Simplified character maps to several Traditional ones. Examples: 头发 -> 頭髮 not 頭發 ("hair"); 后来 -> 後來 but 皇后 ("queen"); 干杯 -> 乾杯, 干嘛 -> 幹嘛; 面条 -> 麵條 vs 见面 -> 見面; 一只狗 -> 一隻狗 vs 只是 -> 只是. Prevention: write directly in Traditional; check every 发/后/干/面/只/里/台/系/钟 equivalent.
2. **Taiwan vocabulary, not mainland.** "video" 影片 (not 視頻), "software" 軟體, "internet" 網路, "information" 資訊, "quality" 品質, "taxi" 計程車, "subway" 捷運, "scooter" 機車 (also slang "annoying": 很機車), "convenience store" 超商/便利商店, "message" 訊息, "print" 列印, "program/show" 節目, "laptop" 筆電. Prevention: check against MOE dictionary / NAER 樂詞網 (Netflix references); glossary first.
3. **Sentence-final particles carry the speaker's attitude.** English intonation, "you know", "right?", "come on" -> 啦 (casual insistence: 好啦好啦 "fine, fine"), 喔 (friendly notice/warning: 要記得訂閱喔 "remember to subscribe"), 耶 (surprise/enthusiasm: 好可愛耶 "it's so cute"), 欸 (calling attention), 嘛 (obviousness), 吧 (guess/suggestion). Prevention: pick by speech act from the intent field; avoid 呢/呀 overuse, which reads mainland or childish in Taiwan.
4. **No erhua; Taiwan word forms.** English "here/where/a bit" -> 這裡/哪裡/一點 (not 這兒/哪兒/一點兒). Prevention: delete every 兒 suffix except in real words (女兒).
5. **Past and completion.** English past tense is not 了. "I went to Japan once" -> 我去過日本; "Did you eat?" -> 你吃了嗎 / 你有吃嗎. Taiwanese colloquial 有 + verb ("我有去" "I did go") fits casual speech. Prevention: choose 了/過/在/有 by meaning, not by English tense.
6. **Measure words.** "a video" -> 一支影片 / 一部影片 (支 is common in Taiwanese YouTube talk, confidence: medium), "a cat" 一隻貓, "a shop" 一家店. Do not use 個 for everything; drop English "a" when not counting.
7. **Name transliteration differs from the mainland.** Trump 川普 (PRC 特朗普), Obama 歐巴馬, Taylor Swift 泰勒絲, Sydney 雪梨, New Zealand 紐西蘭, Italy 義大利. No interpunct between given and family name (Netflix TC rule; PRC uses ·). Korean names: use the Chinese-character name only if officially established (e.g. idol names used by Taiwanese media); otherwise keep the glossary romanization (confidence: low). Brands: keep the known Latin name if that is Taiwanese usage (YouTube, IG, LINE).
8. **English word order and long modifiers.** "the guy I met yesterday at the café" -> 我昨天在咖啡廳遇到的那個人. Time/place before the verb; split chains of more than two 的.
9. **Passive 被 is adversative.** "It was uploaded yesterday" -> 昨天上傳了, not 昨天被上傳了. Keep 被 for misfortune: 我被罵了 "I got scolded".
10. **的/得/地 and 在/再, 做/作.** Common visible errors: 跑得很快 (complement), 慢慢地走, 再見 (again) vs 在家 (at). Prevention: check every "de" and "zai".
11. **False friends and calques.** "Make sense" -> 有道理 / 說得通; "I'm good" (refusing) -> 不用了，謝謝; "literally" (intensifier) -> 真的 / 根本; "crush" -> 暗戀的人; "my bad" -> 我的錯 / 抱歉啦; "Oh my God" -> 天啊 / 我的天 (not 我的上帝). Translate the function.
12. **Kinship terms are specific.** "aunt" 阿姨/姑姑/舅媽/嬸嬸; "sister" 姊姊/妹妹 (MOE form 姊; 姐 also seen). If cues don't resolve age, use the name or generic 阿姨/叔叔 and list a question.
13. **Culture references and measures.** Keep currency as spoken (美元, 韓元); never convert to 新台幣 (Netflix). Convert imperial units to metric unless relevant. Don't convert ROC (民國) years. Taiwanese viewers know Korean culture well: 歐巴, 韓式炸雞, 撒嬌 need no explanation.
14. **Brevity at 9 CPS / 16 chars.** Cut English fillers ("like", "basically"), redundant pronouns and repetitions first; four-character idioms sparingly (stiff in casual talk). Never cut the speech act or emotional strength.

## 5. Idiom, humor, slang, profanity
- Idioms by function: "piece of cake" -> 小事一樁 / 超簡單; "spill the tea" -> 爆料.
- Taiwan-wide Mandarin slang that fits casual creators: 超扯/好扯 (absurd), 傻眼 (speechless), 很瞎 (lame/ridiculous), 厭世 (jaded), 小確幸 (small happiness), 已讀不回 (left on read). Mainland net slang (yyds, 絕絕子, 卧槽, 牛逼) is wrong here. Hokkien forms (母湯, 三小, 北七) are understood in Taiwan but Netflix says avoid non-widely-understood dialect: use only if the tone notes call for strong local flavor (confidence: low).
- Code-mixed English is normal in Taiwanese speech: OK, vlog, YouTube, IG, tag, call, PO文 (post). Keep only where natural; translate other English.
- Profanity: match severity, never censor (Netflix). Mild "damn/shit" -> 靠 / 該死; "what the hell" -> 搞什麼鬼; strong "fuck" -> 幹 (Hokkien-origin, very strong, widely used) or 他媽的; insult "idiot" -> 白痴. 靠北 is Hokkien and coarse (confidence: low on strength mapping). Do not escalate to mother insults.
- Puns: homophone puns (諧音梗) may replace English puns; flag for the specialist.

## 6. Sensitive terminology
- Cross-strait naming: 中國 / 中國大陸 / 對岸 for the PRC; avoid mainland formulas (中國台灣, 內地, 祖國, 普通話 for Taiwan's language: Taiwan says 國語/華語). 臺/台 both valid; MOE official form is 臺, everyday 台. Flag; never decide publication.
- LGBTQ (same-sex marriage legal in Taiwan since 2019): 同志 (= LGBTQ/gay in Taiwan, not "comrade"), 女同志, 拉子 (community word), 跨性別, 非二元, 出櫃, 婚姻平權. Avoid 人妖, 娘炮, 死gay (slurs).
- Disability: 身心障礙者 (official), 視障/聽障; avoid 殘廢, 瞎子, 聾子, 智障 as labels.
- Mental health (Taiwan forms): 憂鬱症 (PRC 抑鬱症), 焦慮症, 思覺失調症 (Taiwan's renamed term for schizophrenia, replacing 精神分裂症; confidence: medium). 神經病/瘋子 are insults.
- Indigenous peoples: 原住民 / 原住民族 (preferred); avoid 山地人, 番.

## 7. Typography and numbers
- Full-width punctuation only (exceptions: dual-speaker hyphen, abbreviation periods like M.B.A.). Unlike the PRC guide, commas ，stay inside lines; no period 。anywhere; never end a line or subtitle with ，or 、. ？ and ！ allowed; no ?!, ??, !!.
- Quotes 「」, nested 『』, no spaces (MOE + Netflix). Air quotes/sarcastic "so-called" -> 「」. Titles of works in 《》. No italics.
- Ellipsis U+2026 (…) for pauses/interruptions; no ellipsis or dash when a sentence simply continues into the next subtitle; mid-sentence start: …attached to the first word.
- Two speakers: "-" without space, one per line: -你要去嗎 / -不要.
- Numbers: half-width Arabic (1, 2, 3); no thousands comma in 4-digit numbers; rounded large numbers in characters (五千, 四十億); never mix numerals and characters in one figure. Rounded time 四點; exact 3點15分. Weekdays in characters (星期二 / 週二 / 禮拜二). Dates 2025年3月5日.
- No spaces between Chinese characters. Line-start prohibited: ，、？！：」』）…; line-end prohibited: 「『（《.

## 8. Subtitle limits
```yaml
subtitle_limits:
  max_lines: 2
  max_chars_per_line: 16
  max_cps: 9
  counting: characters
  count_spaces: true
  count_punctuation: true
  min_duration_sec: 0.833
  max_duration_sec: 7
  direction: ltr
  no_space_script: true
  line_break_rules:
    - keep one line unless over 16 characters; prefer bottom-heavy (top line shorter)
    - do not leave only one or two words alone on the top line
    - do not split a word, a number+measure word+noun phrase, or a verb from its 了/過/得 complement
    - never end a line or subtitle with ，or 、; no 。at all
    - do not start a line with closing punctuation, ，、？！ or …; do not end a line with 「『（《
  source: https://partnerhelp.netflixstudios.com/hc/en-us/articles/215994807-Traditional-Chinese-Timed-Text-Style-Guide (lines, 16 chars, 9 CPS adult); durations from https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements
  confidence: medium
```

## 9. YouTube
- Choose "Chinese (Taiwan)", code zh-TW (per language-config). Third-party caption listings show zh-TW = "Chinese (Taiwan)" and zh-Hant = "Chinese (Traditional)" as separate tracks; do not pick Simplified, China or Hong Kong entries. Korean UI label probably 중국어(대만) (unverified). Labels were not confirmed in YouTube Help or Studio itself; verify at upload. UTF-8 SRT.

## 10. Quality red flags
- Simplified characters or wrong one-to-many conversions (頭發, 後 for 皇后, 干 for 乾/幹); mainland vocabulary (視頻, 軟件, 信息, 質量, 出租車); erhua (這兒); “” quotes; periods 。; commas at line end; interpunct in names; PRC transliterations (特朗普, 悉尼); 它 for animals; mainland slang (卧槽, yyds); Cantonese forms; 您 to viewers; flat lines with no particles or overloaded 呢/呀; 了 on every past verb; 被 overuse.
- Back-checker and specialist must double-check: script purity, Taiwan vocabulary, punctuation rule, 16/9 CPS, pronoun gender, T/V per pair, particle tone, profanity strength.

## 11. Default decisions for the language-specialist
- Viewers: 大家 / 你們 / 各位; elders and service: 您; mock-polite only if logged. 你 rather than 妳 unless logged.
- Unknown gender: name or role noun; 他 only for clearly male; TA only if the pack marks non-binary.
- Animals: 牠. Names: Taiwan's established transliteration, no interpunct; Korean names in glossary romanization unless an official Chinese name exists.
- Hokkien slang and profanity: Mandarin equivalents first; Hokkien only when tone notes justify it.
- CPS cuts: fillers -> pronouns -> repetitions -> particles; never the speech act or emotional strength.

## 12. Confidence and limits
- Limits come from the Netflix TV guide (medium; YouTube viewers may tolerate more). The guide does not say whether full-width punctuation and Latin letters count as one character each (confidence: low).
- YouTube Studio label/code (zh-TW "Chinese (Taiwan)" vs zh-Hant "Chinese (Traditional)") and Korean UI label are from third-party sources, unverified in Studio.
- Native review needed: 妳 vs 你 default, 支 as video classifier, gender-neutral TA, Hokkien profanity strength (幹, 靠北), slang longevity, Korean-name policy, 思覺失調症 and other sensitive-term currency.
