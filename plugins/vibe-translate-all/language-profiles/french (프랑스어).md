---
language: French
language_ko: 프랑스어
language_code: fr
profile_file: french (프랑스어).md
rank_tier: 1
created: 2026-11-08
sources:
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/217351577-French-France-Timed-Text-Style-Guide (Netflix French (France) guide: 42 chars/line, 2 lines, 17 CPS adult, punctuation, numbers, quotes, ellipsis, accents on capitals; change log last entry 2025-10-17)
  - https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617 (Netflix general requirements: 2 lines max, min 5/6 s, max 7 s)
  - http://www.cnrtl.fr/definition/ (TLFi, cited by the Netflix French guide as the language reference)
  - http://www.orthographe-recommandee.info/ (rectified spelling, cited by the Netflix French guide)
  - https://www.debian.org/international/french/typographie (French typography: non-breaking spaces before ; : ! ?)
  - https://wiki.openoffice.org/wiki/Non_Breaking_Spaces_Before_Punctuation_In_French_(espaces_insécables) (narrow no-break space U+202F font/software support problems)
  - https://www.senat.fr/lessentiel/ppl21-404.pdf (2017 circular restricts "écriture inclusive" in texts published in the Journal officiel)
  - https://www.leclubdesjuristes.com/societe/ecriture-inclusive-1362/ (2021 Education ministry circular, Conseil d'État position)
  - https://www.hanna-eng.com/guides/normes-sous-titrage/ (traditional French subtitling is tighter: about 36-42 chars, 14-15 CPS)
  - https://sublingo.cc/guides/subtitle-specs-by-language (secondary: French 42 chars / 17 CPS)
overall_confidence: medium
native_review_recommended: false
native_reviewed: false
---

# French (프랑스어): English -> French translation profile

## 1. Target variety and audience
- Standard metropolitan French (France), Latin script, per language-config. Not Canadian French: avoid Québec forms ("char", "magasiner", "divulgâcher", "courriel" as everyday speech, "c'est le fun") and Belgian/Swiss numerals ("septante", "nonante"); write "soixante-dix", "quatre-vingt-dix".
- Audience: France first, then Belgium, Switzerland, Québec, francophone Africa. Metropolitan standard with mild spoken informality is understood by all of them; avoid Paris-only argot and verlan beyond the very common ("ouf", "relou").

## 2. Register and address
- Default for creator videos: spoken, relaxed "français courant" (not literary, not banlieue slang).
- T/V system: "tu" (intimate/peer) vs "vous" (formal singular AND every plural). English "you" shows neither.
- Speaker addressing the audience: default "vous" (collective plural: "Je vais vous montrer…"). This is not stiff in French because it reads as plural. Use "tu" toward viewers only if the context pack shows the creator speaks to a single viewer in a chummy way; then keep it for the whole video.
- Between people in the video, map the pack's relationship cues: friends, siblings, partners, same-age peers, children, and younger people addressed by older ones -> tu; elders addressed by younger people outside the family, strangers, customers, teachers, bosses, first meetings -> vous. Parents are "tu" in modern France even when the original shows deference.
- Asymmetric pairs are normal (teacher says "tu" to a student, student says "vous" back). A switch from vous to tu marks growing intimacy: keep it only where the pack's decision log shows the shift.

## 3. Pronouns, gender and number
- Not pro-drop: every finite verb needs a subject ("Suis fatigué" only as deliberate slang). Pronoun choice therefore cannot be avoided.
- Gender agreement reaches the SPEAKER: "I'm tired / ready / sure / happy" -> "fatigué/fatiguée", "prêt/prête", "sûr/sûre", "content/contente"; "I went" -> "je suis allé/allée" (être verbs, reflexives). English "I" hides the speaker's gender, so check the pack's speaker profile before every first-person adjective or être-participle.
- "on" replaces "nous" in speech ("on est allés" = we went); with "on" = we, adjectives/participles agree with the real group ("on est contentes" for women only).
- "they": "ils" (any group with one male or unknown) / "elles" (all female). Singular "they" for a known person: use the gender in the pack; for an anonymous person use "cette personne", "quelqu'un", or rephrase. Non-binary "iel" exists in Le Robert but is marked; use it only if the pack shows the person's own pronouns (confidence: medium).
- Gendered nouns without a neutral: "un ami / une amie", "mon copain / ma copine" (= boyfriend/girlfriend or friend), "un voisin / une voisine". English "partner" -> "mon/ma partenaire" sounds administrative; prefer "mon copain/ma copine", "mon/ma conjoint(e)" by context. Unknown gender -> rephrase ("la personne avec qui je sors") and add to the specialist's list.
- Job titles: use feminine forms for women ("autrice", "la médecin", "professeure") per the Netflix French guide.

## 4. English -> French contrasts (core)
1. **you = tu / vous**. Example: "Do you want some?" -> "T'en veux ?" (tu, casual) / "Vous en voulez ?" (vous). Prevention: section 2 per speaker pair; never mix within a pair; imperatives too ("Regarde !" vs "Regardez !").
2. **Speaker and listener gender in agreement**. Example: "I was so scared" -> "J'ai eu tellement peur" (neutral) vs "J'étais terrifiée" (female). Prevention: speaker gender from the pack; when unknown, prefer constructions without agreement (avoir + noun, "ça m'a fait peur").
3. **Passé composé vs imparfait; never passé simple in speech**. English simple past hides aspect. Example: "I lived in Seoul when I met him" -> "J'habitais à Séoul quand je l'ai rencontré". "Il vint" / "nous allâmes" in a vlog is a strong AI red flag. Prevention: completed events -> passé composé, background/habit -> imparfait.
4. **"for/since" + present**. Example: "I've been doing this for five years" -> "Je fais ça depuis cinq ans" (present), not "J'ai fait ça pour cinq ans" (calque, wrong).
5. **Spoken questions**. Example: "Are you serious?" -> "T'es sérieux ?" / "Sérieux ?"; inversion "Êtes-vous sérieux ?" sounds formal/written. Prevention: intonation or "est-ce que" questions in casual speech.
6. **"ne" dropping and colloquial contractions**. Spoken French drops "ne" ("je sais pas", "c'est pas grave") and contracts "tu es" -> "t'es", "il y a" -> "y a". Prevention: in casual blocks, dropping "ne" is natural and saves characters; keep it per speaker consistently; full "ne… pas" for formal speakers.
7. **Subjunctive triggers**. Example: "I want you to come" -> "Je veux que tu viennes" (not "Je veux toi venir"); also after "il faut que", "pour que", "avant que", "bien que". Prevention: check every "want/need/before/so that/although" sentence.
8. **False friends**. "actually" -> "en fait" (not "actuellement" = currently); "eventually" -> "finalement / au final" (not "éventuellement" = possibly); "excited" -> "trop content / j'ai hâte" ("excité" can mean aroused/agitated); "college" -> "la fac / l'université" ("collège" = middle school); "library" -> "bibliothèque" ("librairie" = bookshop); "sensible" -> "raisonnable" ("sensible" = sensitive); "to realize" -> "se rendre compte"; "to assist" -> "aider" ("assister à" = attend); "to support" (a person) -> "soutenir" ("supporter" = tolerate).
9. **Calques from English**. "That makes sense" -> "C'est logique / Ça se tient" (not "Ça fait du sens", Québec/calque); "definitely" -> "carrément / clairement / sans hésiter" ("définitivement" = permanently); "I'm full" -> "J'ai trop mangé / Je n'en peux plus" (not "Je suis plein(e)"); "Have a good day" stays short: "Bonne journée".
10. **Discourse markers**. "like" -> "genre", "so" -> "du coup / bref", "you know" -> "tu vois / tu sais", "I mean" -> "enfin / je veux dire", "totally/super" -> "grave / trop / carrément", "literally" -> often drop ("littéralement" is overused). Prevention: translate the function; drop when CPS requires.
11. **Elision and obligatory contractions**. "je ai", "si il", "de le", "à les" are errors: "j'ai", "s'il", "du", "aux"; "parce que il" -> "parce qu'il". Prevention: back-checker scans for unelided vowel clashes.
12. **Body parts take the article, not the possessive**. Example: "I broke my arm" -> "Je me suis cassé le bras", not "J'ai cassé mon bras".
13. **Text expansion**. French usually runs longer than English (common industry estimate around 15-25%; confidence: low), yet the CPS limit is the same 17. Prevention: drop "ne", use "on", "ça", "t'es", "y a" in casual speech, shorter synonyms, avoid "est-ce que".
14. **Proper nouns, places, culture**. Korean personal names: keep the romanization used in the approved English. Country/city names take French forms and articles: "la Corée du Sud", "à Séoul", "en Corée"; nationality adjectives are lowercase ("coréen"), people nouns capitalized ("les Coréens"). School levels: "high school" -> "le lycée", "senior year" -> "la terminale", "middle school" -> "le collège". US/UK units -> metric unless the number itself matters. Currency: "10 000 wons" / "dix dollars".

## 5. Idiom, humor, slang, profanity
- Idioms: translate the effect ("a piece of cake" -> "fastoche / les doigts dans le nez"; "break a leg" -> "merde !" (theatre luck), else "bonne chance"). Puns: rebuild in French only if the specialist proposes one; else keep the point and flag.
- Profanity: never censor or soften (Netflix French guide). Approximate scale: "damn" -> "mince / zut" (mild) or "merde"; "shit" -> "merde"; "fuck" (interjection) -> "putain"; "what the fuck" -> "c'est quoi ce bordel"; "fuck you" -> "va te faire foutre"; "asshole" -> "connard/connasse" (gendered). "Putain" is very frequent and slightly weaker than English "fuck" as a filler, stronger when aimed at someone (confidence: medium).
- "Oh my god" -> "Oh là là", "Mon Dieu", "Sérieux ?" by tone; avoid always "Oh mon Dieu" (dubbed feel).
- Loanwords that stay in France: OK, cool, fun, week-end, like (un like), live, vlog, spoiler, crush, coming out, YouTubeur/YouTubeuse. Do not use Québec replacements.

## 6. Sensitive terminology
- LGBTQ: "gay", "lesbienne", "bi", "personne trans", "faire son coming out"; "homosexuel" is clinical, "transsexuel" outdated; "queer" kept. Slurs ("pédé", "gouine") only if the English has the matching slur and intent confirms it.
- Disability: "personne en situation de handicap" (formal), "handicapé" acceptable in speech; avoid "invalide", "attardé".
- Race: the word "race" is politically loaded in France; prefer the English speaker's concrete term ("noir", lowercase per Netflix; "racisé" is activist vocabulary: flag).
- Religion: never conflate "musulman" (Muslim) with "islamiste" (Islamist). Laïcité topics are politically charged: flag, do not editorialize.
- Inclusive writing: point médian forms ("ami·es") are contested and banned in official texts (2017 circular); default to doubled or epicene forms ("mes amis et amies", "les gens"); flag if the creator's own usage suggests inclusive forms.
- Suicide: "se suicider", "mettre fin à ses jours"; avoid "commettre un suicide" (calque, criminalizing).

## 7. Typography and numbers
- Space before "?", "!" and ":" and a space after ":" (Netflix French guide). Use U+00A0 no-break space so the mark never wraps to the next line; avoid U+202F (font/player support problems).
- No semicolons in subtitles (Netflix French guide).
- Quotation marks: straight double quotes without inner spaces, single quotes inside (Netflix French guide: Il m'a dit : "Reviens demain."). Guillemets « » are print standard but not the Netflix subtitle rule.
- Ellipsis: single character "…" (U+2026); for a pause of 2 s+ or interruption; not for a sentence carried over to the next subtitle.
- Dialogue: "- " (hyphen + space) at the start of each speaker's line, one speaker per line.
- Numbers: spell out one to ten ("deux"), numerals above ten; decimal comma "2,50"; thousands with no-break space "1 900" (not years: "1990"); "15 %", "200 kg", "3 000 €" with no-break space. Time: 24 h, "14 h" or "14h10". Dates: "2 janvier 2025" (lowercase month and weekday). Ordinals: "1er", "2e".
- Capitals keep accents ("À", "É", "Ç", "ÉTATS-UNIS"). Write ligatures "œ" ("cœur", "sœur"). Lowercase days, months, languages, nationality adjectives.
- Abbreviations: "M.", "Mme", "Mlle", "Dr", "Pr", "min" (no periods except M.).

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
    - keep one line unless it exceeds 42 characters
    - prefer a bottom-heavy shape; never leave only one or two words on the top line
    - break at clause or phrase boundaries
    - never separate article/determiner from noun, preposition from object, subject pronoun from verb, auxiliary from participle, or "ne" from the verb
    - never start a line with ? ! : % or a currency sign (use U+00A0 before them)
    - never separate a number from its unit, or M./Mme from the name
  source: https://partnerhelp.netflixstudios.com/hc/en-us/articles/217351577-French-France-Timed-Text-Style-Guide
  confidence: high
```
(Durations from https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617. The 20 CPS value in the Netflix French guide applies to SDH only, not to translated subtitles.)

## 9. YouTube
- Use "French" (code "fr") as in language-config. YouTube also offers regional entries such as "French (France)" and "French (Canada)" according to third-party lists; their exact Studio labels and codes (fr-FR, fr-CA) were not verified in this session. Korean UI label presumably "프랑스어", not verified. File encoding: UTF-8 (needed for accents, œ, …, and U+00A0).

## 10. Quality red flags
- tu/vous mixing within a pair; "tu" to the audience when the pack does not support it.
- Masculine default for a female speaker ("je suis prêt" said by a woman).
- Passé simple, inversion questions, full "ne" plus slang in the same line (register clash).
- False friends and calques listed in 4.8-4.9; "pour cinq ans" for duration.
- Missing elision ("si il"), missing accents on capitals, "oe" for "œ", three dots instead of "…", no space before ? ! :, semicolons, decimal point, Québec or Belgian vocabulary.
- Back-checker and specialist must double-check: speaker gender agreement, tu/vous, tense aspect, profanity intensity.

## 11. Default decisions for the language-specialist
- Address: audience = vous (plural); peers/family/partners = tu; elders, strangers, professionals = vous.
- Unknown gender: rephrase to avoid agreement; else masculine generic for mixed or unknown groups; for an individual, never guess: list it.
- Casual speech: drop "ne", use "on", "ça", "t'es"; keep full forms for formal speakers.
- Vocabulary: metropolitan French; loanword only if commonly used in France.
- Numbers, quotes, punctuation: section 7.

## 12. Confidence and limits
- Subtitle limits come from the official Netflix French (France) guide (confidence: high). Traditional French cinema subtitling is tighter (about 36-42 chars, 14-15 CPS per hanna-eng.com); this profile follows Netflix.
- Text expansion percentage (confidence: low). "putain" intensity mapping and "iel" usage (confidence: medium). Le Robert "iel" entry not fetched (403).
- YouTube Studio labels and fr-FR/fr-CA codes, Korean UI label: unverified.
- Native review is optional; useful for slang choices and the vous-vs-tu default toward viewers.
