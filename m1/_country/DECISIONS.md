# Module 1 country demos: contextualization decisions log (30 Dec 2026)

Demos: m1/br, m1/kh, m1/id, m1/la, m1/my, m1/mm, m1/ph, m1/sg (sg/ms + sg/zh), m1/tl, m1/vn, plus m1/th (Stage A standard).
Built with m1/_country/build.py on the aligned Thailand build (m1/th). m0/ is read only. No ElevenLabs was used for any new country
(images or voice). Approved stories: m1/_country/stories.py (also STORIES.md and the project doc "M1 contextualized stories (approved)").

## Decisions that apply to every country

| Decision | Choice | Rationale | Who |
|---|---|---|---|
| Story, question and feedback text | Verbatim from the approved M1 story table (30 Dec 2026); MC citation per cell in stories.py | Research integrity: screen text stays as agreed | ID lead (table), Claude (build) |
| Accountability | 2-point feedback ends "The design pulls, but [name] still chooses when to stop…"; 0-point starts "Self-control matters, but it's not the whole story." | ID lead correction: no blame shift to the feature | ID lead |
| Thailand rebuilt | TH-PRE-4, TH-POST-4, FB2 and FB0 changed to the rule above; EN (Kokoro) and TH (ElevenLabs, existing voices) re-recorded for those lines only | Same rule as the other countries | ID lead / Claude |
| Languages | English + country language on screen; Singapore: two builds (sg/ms, sg/zh) | Brief | ID lead |
| English voice-over | Kokoro af_bella 1.05: new story, question and feedback lines and every line changed for the country; other lines reuse the Thailand recordings | Brief | Claude |
| Second-language voice | Device voice; the audio menu keeps the language | Brief (no ElevenLabs VO for new countries) | ID lead |
| Thailand-only lesson lines | [LINE] → "Chat", [Mae]/[Pa] → Mum/Dad, references to the Thai stories removed, "(no Thai data)" removed (generic.py) | Lines named Thai apps, family words and the Thai stories | Claude, for review |
| Fun Facts card 2 | Thai survey card replaced by each country's own supporting data from MC 1.2 (per country below) | Country evidence only; no invented figures | Claude, for review |
| Report tutorial helpline | "[localise: helpline]" → the country child helpline (Child Helpline International list, Dec 2026) | Safeguarding; all numbers to be confirmed by country teams | Claude, flagged |
| Design cards | Thai-baked card pictures replaced by the English pictures in every language | Only Thai text was baked | Claude |
| Pictures | Existing M0/M1 scenes only, mapped per slide; non-16:9 sources fitted with a blurred fill | Brief order: existing scenes first; no new renders were needed | Claude |
| Local words | [Brackets] in the table only; brackets stripped from every translation and caption | Brief | Claude |
| Translations | ID-team draft (tr_src/), shared M1 lines per language plus each country's story lines | Native review needed for every language | Claude, for review |
| Results | Unchanged engine: PreResults, ContentResults {Diamond}, PostResults First/Last/Post Avg. + 12 numbers; unlimited retakes | M0 Thailand standard | Claude |

## Per country

| Country | Language | Scenes (pre / lesson / post) | Card 2 (MC 1.2) | Helpline | Flags for review |
|---|---|---|---|---|---|
| Brunei | Bahasa Melayu (ms pack) | kh pre s1, mm pre s2, br pre s1 / br pre s3, kh pre s3, id pre s4 / mm post s1, th post s2, vn post s3, la post s3 | Naing et al., 2024 (≈9 h weekday screen time, 52% poor sleep) | Talian ANAK 121 | Lesson st3 "breakfast" uses a kitchen scene with an adult; Malay is Malaysia-based draft |
