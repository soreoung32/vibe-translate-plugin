---
language: Japanese
language_ko: 일본어
language_code: ja
profile_file: japanese (일본어).md
rank_tier: 1
created: 2026-11-07
sources:
  - https://guidelines.happyscribe.com/351e9c9d007144e4aeee11ac421bbce2 (Japanese subtitle rules summarizing the Netflix Japanese Timed Text Style Guide: 2 lines, 13-16 chars/line, 4 CPS, punctuation rules)
  - https://backlothelp.netflix.com/hc/en-us/articles/215767517 (Netflix Japanese guide; page could not be fetched in this session)
  - https://www.languagesunlimited.com/?p=17279 (Netflix general duration limits)
overall_confidence: medium
native_review_recommended: false
native_reviewed: false
---

# Japanese (일본어): English -> Japanese translation profile

## 1. Target variety and audience
- Standard (Tokyo-based) Japanese, mixed kanji and kana, horizontal subtitles. Audience: viewers in Japan and Japanese-speaking diaspora. No dialect (Kansai etc.) unless the intent file marks the speaker's regional voice.

## 2. Register and address
- Japanese has speech levels, not T/V pronouns: plain/casual (だ、する), polite (です・ます), and honorific/humble keigo (尊敬語・謙譲語). Default for creator-to-viewer talk: friendly です・ます, with plain-form endings allowed in excited or joking asides when the original voice does so.
- Mapping cues from the context pack: close friends or same-age peers -> plain form; seniors, strangers, customers, first meetings -> です・ます, keigo in service or formal contexts; one speaker may use different levels to different listeners, so assign the level per (speaker -> listener) pair and keep it for the whole video.
- Name suffixes carry relationship: さん (neutral), ちゃん (intimate, small or beloved), くん (male junior or peer), 先生 (teacher, doctor, expert). English has none, so choose from the relationship cues and log the decision.

## 3. Pronouns, gender and number
- Subjects and "you" are usually omitted. First-person words encode identity: 私 (neutral/polite), 僕 (male, soft), 俺 (male, rough), あたし (casual feminine), 自分 (reflexive, sports/Kansai). Second person あなた is distant or confrontational; prefer the name + suffix, a title, or omission.
- No grammatical gender or articles. Plural is mostly unmarked (友達 vs 友達たち only for emphasis); "they" is omitted, or 彼ら/彼女たち only when needed. Unknown gender: omit the pronoun and use the name or noun.
- Do not impose 女性語/男性語 sentence endings (わ、のよ、ぞ、ぜ) unless the pack's intent or tone notes show the speaker's gendered voice.

## 4. English -> Japanese contrasts (core)
1. **Overt "I/you" vs omitted subjects**. Cause: English needs subjects. Example: "I told you I love you" -> 「好きって言ったでしょ」 with no pronouns; literal 「私はあなたを愛していると言いました」 reads like a textbook. Prevention: drop subjects unless a contrast or ambiguity needs them.
2. **First-person word as identity**. Example: "I'm not like that" -> 僕はそんなやつじゃない / 俺は… / 私はそんな人じゃない: three different characters. Prevention: take the word from the speaker's profile in the pack; default 私 only for neutral or polite speech.
3. **Speech level per listener**. Example: "Thank you" -> ありがとう (peer) / ありがとうございます (polite) / 恐れ入ります (formal service). Prevention: derive from the pair table in section 2.
4. **Sentence-final particles carry the English intonation**. ね (seeking agreement), よ (assertion), かな (wondering), じゃん (casual "right?"), よね (checking). Example: "It's cold, right?" -> 寒いよね. Prevention: for every English tag question, emphasis or soft hedge, pick the particle that does the same job; avoid flat endings that sound cold.
5. **Verb-final structure delays the key information**. English puts the verb and the point early; Japanese ends with verb and negation ("... ではなかった"). Prevention: build lines at bunsetsu (phrase) boundaries so the line break does not hide the ending; keep the negation or question marker in the same block as its verb.
6. **No future tense, different aspect**. "I'll go" -> 行く; "I've been waiting" -> 待ってた/待っていた; "I've lost it" -> なくしちゃった. Prevention: use ている/てしまった/ておく to encode progressive, resultative or regretful meaning, not literal "have + past participle".
7. **Counters and absent articles**. "two cats" -> 2匹の猫 (animals 匹, people 人, flat things 枚, long things 本); "a/the" disappears. Prevention: choose the right counter; do not use 一つ for everything.
8. **Family and relation terms depend on whose**. "my mom" to outsiders -> 母; "your mom" -> お母さん; direct address or casual -> ママ/お母さん. English "mom" is one word. Prevention: choose by speaker and listener.
9. **Wasei-eigo and katakana false friends**. マンション (apartment building), スマート (slim), クレーム (complaint), カンニング (cheating), ナイーブ (sensitive), テンション (energy level). Prevention: do not assume the katakana word matches the English meaning; verify.
10. **Apology and thanks have registers**. "sorry" -> ごめん / ごめんね / すみません / 申し訳ありません; also "excuse me" and "thanks" overlap with すみません. Prevention: pick by relationship and offense size.
11. **Profanity and insults are milder in the lexicon**. English "fuck / shit" -> くそ / ちくしょう / ふざけんな; 死ね and ぶっ殺す are far stronger than most English swears. Prevention: match the emotional strength, not the dictionary equivalent.
12. **Wordplay and manzai-style banter**. English puns usually fail; ツッコミ (retort) and ボケ (silly line) rhythm can recreate comic timing. Prevention: flag untranslatable puns for the specialist; keep the joke's function.
13. **Character economy vs 4 CPS**. Kanji pack meaning densely, but the limit is strict (section 8). Plain form is shorter than です・ます; dropping subjects and particles (は、を) in speech-like lines saves characters. Prevention: shorten with these, not by cutting content.

## 5. Idiom, humor, slang, profanity
- Replace English idioms with Japanese functional equivalents (「break a leg」 -> 頑張って). Internet slang: 草, ワロタ only if the speaker is clearly a heavy net user. Loanwords stay in katakana when Japanese viewers use them (ポッドキャスト, アプリ).

## 6. Sensitive terminology
- Identity: レズビアン, ゲイ, バイセクシュアル, トランスジェンダー are standard; カミングアウト is the normal rendering of "coming out"; ホモ is derogatory; 同性愛者 is clinical-neutral. "Queer" is usually クィア in katakana.
- Disability: 障害者 (current standard; 障がい者 variant used by some institutions). Avoid discriminatory terms like 気違い, めくら, つんぼ. Politics/history terms (e.g., 竹島/Takeshima, 尖閣) are contested: flag, never decide.

## 7. Typography and numbers
- Per the Netflix Japanese guide (via secondary summary): do not use 「。」 or 「、」; replace 「、」 with a half-width space and 「。」 with a full-width space (U+3000). Write ？ and ！ full-width; follow them with a full-width space if a new sentence continues on the same line.
- Quotation marks 「」 and 『』; ellipsis …… (two) or ...; long vowel ー; dash ー or ―. Official titles with built-in punctuation keep it.
- Numbers: Arabic numerals (half-width) for counts and dates; kanji numerals only in fixed phrases (一人, 一緒). Western names in katakana, middle dot ・ between parts, given-family order as in English.
- No spaces between words. Line-start prohibited: ）」』、。！？ー and small kana (っゃゅょ); line-end prohibited: （「『.

## 8. Subtitle limits
```yaml
subtitle_limits:
  max_lines: 2
  max_chars_per_line: 16
  max_cps: 8
  counting: characters
  count_spaces: true
  count_punctuation: true
  min_duration_sec: 0.833
  max_duration_sec: 7
  direction: ltr
  no_space_script: true
  line_break_rules:
    - break at bunsetsu (phrase) boundaries, never inside a word or between a verb and its negation or question marker
    - do not start a line with closing brackets, ！？, ー or small kana
    - do not end a line with an opening bracket
    - target 13 characters per line; 16 is the hard maximum
  source: lines/characters per line from https://guidelines.happyscribe.com/351e9c9d007144e4aeee11ac421bbce2 (Netflix Japanese guide summary); max_cps 8 is an ESTIMATED YouTube relaxation approved by the creator (Netflix's own limit is 4 CPS)
  confidence: low
```

## 9. YouTube
- YouTube Studio language: Japanese (ja). Korean UI label (일본어) not verified. UTF-8.

## 10. Quality red flags
- あなた/私は repeated like English; inconsistent です・ます vs plain within one speaker-listener pair; wrong 僕/俺/私; periods 「。」 left in; half-width ? ! mixed with full-width; lines broken mid-word; katakana overload; textbook-literal tenses; English profanity rendered at 死ね strength; name suffixes missing or wrong.
- Back-checker and specialist must double-check: speech-level consistency per pair, first-person choice, particle tone, punctuation rules, and every block against the 16 and 4 CPS limits.

## 11. Default decisions for the language-specialist
- Speech level: viewers and strangers -> です・ます; peers/friends/intimates -> plain; seniors/service -> です・ます up to keigo when the pack shows deference.
- First person: 私 for neutral speakers; 僕/俺/あたし only if tone notes or intent indicate it.
- Second person: omit, then name + suffix, never あなた unless distance or confrontation is intended.
- Name suffixes: さん by default; ちゃん/くん only for clearly intimate or junior pairs.
- Particles: add ね/よ to reproduce English softeners or assertions when the original tone is warm; omit in neutral narration.
- When the CPS limit forces cuts, drop filler and repetition first, then particles, then shift to plain form; never cut speech acts.

## 12. Confidence and limits
- The 13-16 characters per line and punctuation rules come from a secondary summary of the Netflix Japanese guide (confidence: medium). The Netflix reading speed is 4 CPS; the creator chose to relax it for YouTube, and 8 CPS is an estimate, not a verified value (confidence: low). Re-tune it after the pilot by looking at how many blocks are flagged and whether the shortened lines still carry the meaning.
- Gendered speech patterns and regional voice need case-by-case intent. YouTube Korean UI label unverified.
