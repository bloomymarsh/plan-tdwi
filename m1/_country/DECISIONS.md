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
| Cambodia | Khmer (Noto Khmer subset) | kh/pretest/s1, kh/pretest/s3, mm/pretest/s1, id/pretest/s4 / m1 th/pretest/s2, mm/pretest/s2, m1 th/pretest/s4 / id/lesson/st2, id/lesson/st5, br/posttest/s1, la/posttest/s3 | Fact: UNICEF Innocenti & ECPAT, 2023 (20% of caregivers could change privacy settings) | Child Helpline Cambodia 1280 | Pre s4 kitchen scene (mother) reused from M0 Indonesia; post village scenes from M0 Indonesia lesson; lesson st1 reuses the M1 Thai phone close-up (girl video) for the dance video |
| Indonesia | Bahasa Indonesia (from the M0 Indonesia build) | m1 th/pretest/s2, m1 th/pretest/s4, m1 th/pretest/s3, vn/pretest/s1 / my/pretest/s4, la/pretest/s2, ph/pretest/s2 / br/lesson/st1, mm/posttest/s1, mm/lesson/st2, br/posttest/s3 | Fact: Bloomberg Technoz, 2025 (79.73% of Gen Alpha online) | TePSA 1500771 (SAPA 129 also exists; team to choose) | Pre reuses the M1 Thai GRWM/mirror scenes; safeguarding: pre story mentions a school counsellor; consider a referral note |
| Lao PDR | Lao (Noto Lao subset) | la/pretest/s1, la/pretest/s2, mm/pretest/s2, la/lesson/st2 / mm/pretest/s1, br/pretest/s2, kh/pretest/s3 / id/lesson/st5, id/lesson/st2, mm/lesson/st2, br/posttest/s3 | Fact: Oxfam in Laos, 2023 (~120 min phone use after school) | 192 (child protection hotline; unverified) | "Brother" shown only on a card (no older-brother render); [Khang Panya Lao] name to confirm |
| Malaysia | Bahasa Melayu (ms pack) | m1 th/lesson/con1, mm/pretest/s2, ph/pretest/s2, id/pretest/s4 / my/pretest/s3, br/pretest/s2, vn/posttest/s4 / sg/ms/lesson/st2, mm/lesson/st2, sg/ms/lesson/st3, ph/posttest/s2 | Fact: ECPAT, INTERPOL & UNICEF, 2022 (25% shared a smartphone) | Talian Kasih 15999 | Lesson "Addict" label scene uses an adult-with-teens scene from M0 Viet Nam; penang spelled Pulau Pinang in Malay |
| Myanmar | Burmese (Noto Myanmar subset) | la/pretest/s1, kh/pretest/s3, mm/pretest/s2, my/pretest/s3 / my/pretest/s4, la/pretest/s2, ph/pretest/s2 / la/lesson/st1, br/lesson/st3, ph/sc lesson_st3, kh/posttest/s4 | Fact: Radio Free Asia, 2025 (130+ blackouts) | None verified: generic "local support service" placeholder | **Pre story: displacement and news-checking at night: add a psychosocial support note before release**; post s4 shows both parents (story: mother asks) |
| Philippines | Filipino | ph/pretest/s1, vn/pretest/s1, ph/pretest/s2, vn/posttest/s4 / br/pretest/s4, kh/pretest/s3, my/pretest/s3 / br/lesson/st2, vn/posttest/s3, br/posttest/s4, kh/posttest/s4 | Fact: OECD, 2025 (PH 71% heavy device use in and out of school) | Bantay Bata 163 | Post s4 shows parents (story: [Lola]); lesson st1 thought bubble (M0 Brunei scene) shows a mother in a hijab: check fit for Batangas or swap |
| Singapore | Bahasa Melayu (sg/ms) + Chinese Simplified (sg/zh) | ph/pretest/s1, kh/pretest/s1, mm/pretest/s2, my/pretest/s4 / la/lesson/st2, ph/pretest/s2, ph/sc pre_s3 / br/lesson/st5, la/lesson/st1, br/lesson/st3, ph/posttest/s2 | Fact: Ministry of Education Singapore, 2025 (no phones in school hours) — a policy, not research | Tinkle Friend 1800 2744 788 | Singapore Malay reuses the Malaysia-based Malay lines; post s4 shows Mopi alone (sister only on a card) |
| Timor-Leste | Tetun | la/pretest/s1, mm/pretest/s2, la/pretest/s2, id/pretest/s4 / tl/pretest/s1, kh/pretest/s3, vn/pretest/s4 / id/lesson/st2, tl/posttest/s2, tl/posttest/s3, br/posttest/s3 | Fact: The Asia Foundation, 2025 (47% online 2+ h/day) | None verified: generic "local helpline" placeholder | Tetun orthography needs native review; no football render for Tilo (football shown on a card) |
| Viet Nam | Vietnamese | vn/pretest/s4, mm/pretest/s2, m1 th/pretest/s4, ph/pretest/s2 / kh/pretest/s3, br/pretest/s2, br/pretest/s3 / la/lesson/st1, sg/ms/posttest/s4, vn/posttest/s3, kh/posttest/s4 | Fact: VietNamNet, 2024 (Decree 147/2024 limits) | 111 | Pre s1 shows Tilo with phone (game limit shown on a card); post s4 shows both parents (story: mother asks) |

## QC (30 Dec 2026)

| Check | Result |
|---|---|
| Click-through, all screens, both languages (qc.py miss) | 0 console errors, 0 failed requests (404) in all 33 parts |
| Untranslated lines (__trMiss) | 0 after the last fix (one tutorial label was translated twice) |
| English voice-over | Every NARR line has a recording (Thailand reused where unchanged; Kokoro af_bella 1.05 for new lines); read-aloud lines recorded except emoji-only labels |
| Khmer, Lao, Burmese | Render with the bundled Noto subsets (screenshots checked) |
| Results JSON | PreResults {K,A,P,Total}, ContentResults {Diamond}, PostResults First/Last/Post Avg. + 12 numbers (Brunei checked end to end; same engine everywhere) |
| Packages | 33 Storyline zips (pretest/lesson/posttest per build), m0/_country/pack_storyline.py |

## Revision 30 Dec 2026 (user feedback on the lesson)

| # | Decision | Why | Where |
|---|---|---|---|
| R1 | Wrap-up "Which tool will you try this week?" now allows several choices; question reads "Which tools will you try this week? (Only you see this.)" | User asked to allow more than one; the singular question no longer fitted | m1/th/_src/align.py (WRAP_Q), tr_src/<lang>.py EXTRA |
| R2 | The green note ("Nice choice. Try it this week.") sits under the chips, however many rows they wrap to | It overlapped the third row of tools | chips() in align.py; applies to every chips activity |
| R3 | Notification phone redrawn as a lock screen with alert banners (clock, Chat/Game/Video app/TikTok); the moving card now starts from the same lock screen | The old picture read as a comment thread, not notifications | m1/th/_src/notif_lock.py, anim_notif.py; source photo kept in _src/anim_src/f_notif_orig.webp |
| R4 | Thai keeps "LINE" on the Thai banners; every other build shows "Chat" | Same rule as the lesson text ([LINE] -> Chat outside Thailand) | notif_lock.py MSG |
| R5 | Thai narration of the wrap-up unchanged (Thai has no plural); English wrap-up re-recorded (Kokoro af_bella 1.05) | Only the English words changed | m1/th/lesson/audio/en/wrap.mp3 |
| R6 | New plural question translated by Claude for ms, zh, id, fil, vi, tet, km, lo, my | Drafts; native review flag stands | m1/_country/tr_src/ |
| R7 | Singapore Chinese: 9 English read-aloud lines that had no recording now recorded | Found by the read-aloud QC | m1/sg/zh/lesson/audio/en/r/ |
| R8 | Fix: the country add-on now accepts the country language name from the player (ContentLang = "Khmer", "Indonesian" …); it only knew "Thai", so choosing the local language left the screens in English (in the demo shell and in Storyline) | Bug found by the ID lead (Cambodia, Indonesia screenshots) | m1/_country/build.py (LANG_RX, same list as the M0 country add-on); VERSION 20261230c |
| R9 | Tutorial intro: the 3 steps are an accordion (numbered cards, step 1 open, one open at a time; each card shows the step description). "When it helps" moved up; accordion at y 570 | ID lead: the plain list did not read as a process; storyboard approved 31 Dec | m1/th/_src/align.py (ACC); all 7 tutorials, Thailand + 11 countries; VERSION 20261231a. Overlap checked in every build and language (closest: Burmese, 13 px above Back) |
| R10 | Fix: demo player language menu showed the local language twice in Lao PDR, Malaysia, Myanmar, Philippines, Singapore, Timor-Leste and Viet Nam (the local-language audio item had been added to the language menu instead of the audio menu, so it did nothing); the audio menu now has it. Also: the hidden "End of screen" screen-reader text was Thai in every country; now in the country language | Bug found by the ID lead (Malaysia screenshot) | m1/_country/build.py (shell, add-on); VERSION 20261231b. Singapore keeps a third item on purpose: it switches to the sibling build (Malay ↔ Chinese) |

QC after the revision: 0 untranslated lines, 0 console errors, 0 404s in all 33 country parts; read-aloud misses are emoji-only labels. All 12 builds repacked (36 zips). VERSION 20261230b.
