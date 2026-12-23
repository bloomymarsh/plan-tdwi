# Module 0 country demos: contextualization decisions log (23–24 Dec 2026)

Demos: m0/my, m0/sg (sg/ms + sg/zh), m0/ph, m0/vn, m0/mm, m0/la, m0/tl. Built with m0/_country/build.py on the Thailand engine
(same pattern as m0/th, m0/id, m0/br). No ElevenLabs was used (images or voice).

## Decisions that apply to every country

| Decision | Choice | Rationale | Who |
|---|---|---|---|
| Story, question and feedback text | Verbatim from the agreed contextualized story table (M0Y contextualized stories files) | Research integrity: citations stay in the table, screen text stays as agreed | ID lead (table), Claude (build) |
| Languages | English + one local language on screen; local voice-over off until recorded | Lead ID choice ("English + local text") | ID lead |
| Singapore | English + Bahasa Melayu + Chinese: two builds (sg/ms, sg/zh); each language menu links to the other | Lead ID choice; one engine slot per second language | ID lead / Claude |
| English voice-over | Kokoro af_bella 1.05, generated locally; quoted lines by a character voice where the agreed table has one speaker | Standing requirement; free and local | Claude |
| Pictures | 1. existing course scenes; 2. studio renders fitted to 16:9 (blurred, character-free extension); 3. studio cut-outs placed on existing scenes with their own characters removed; no generated or redrawn characters | Lead ID rule: maximize standard key visuals before editing, never generate | ID lead / Claude |
| Slide counts | 3-slide stories kept as 3 (SG pre and lesson, TL pre); engine extended for a 3-slide lesson | "Fewer is fine"; no padding | Claude |
| Local words | [Brackets] mark local words in the table only; never shown on screen in any language | Brackets were leaking into translations | Claude |
| Scripts | Burmese and Lao use a bundled Noto Sans subset (own font family, so clusters shape correctly) and taller narration lines | Windows lab PCs may lack these fonts | Claude |
| Names on cards | Fictional first names added to overlay cards (listed per country) | ID adaptation; needs country-team review | Claude, for review |
| Lesson activities | Rings notes, ★/! cards and plan placeholder rewritten from each country's lesson story | Activities stay the same; content follows the story | Claude, for review |

## Per country

| Country | Local language | Scenes reused / edited | Names added | Flags for review |
|---|---|---|---|---|
| Malaysia | Bahasa Melayu | th/id/br scenes; library crop; night grade | Aisyah, Amir, Hafiz | Pre s2 and s4 reuse library and home scenes |
| Singapore | Bahasa Melayu, Chinese (Simplified) | Studio Mopi Kitchen, Video call, Thinking, On Phone fitted; th/br scenes | Jia Hui, Ethan, Arif | Singapore Malay reuses the Malaysia Malay course lines |
| Philippines | Filipino | Studio Tilo Video Call (and mirror), Tilo scrolling, Scenario 1-2 night, Football pitch, Mopi Stuck, Mopi Video Games | Bea, JM, Paolo | Lesson st1 shows a field, not a basketball court (no court render) |
| Viet Nam | Vietnamese | Mopi & Tilo cut-out in library scene; studio fits; th post night grade; Consult a Trusted Adult | Linh, Khoa, Nam, cô Hương | Pre s1 uses Mopi as Tilo's classmate |
| Myanmar | Burmese | Studio Tilo Reading, Tilo Stressed, Mopi Hopescrolling, Questioning (night), Thinking, Football pitch | Su Su, Ko Aung, Kyaw, Htet | **Pre story is a sextortion threat: add a localised helpline/referral note before release** |
| Lao PDR | Lao | Tilo cut-out on the character-free side of the village scene; Mopi & Tilo cut-out in library as the ICT class; studio fits | Vone, Kham | No temple or classroom render; grandfather and uncle reuse adult figures from existing scenes |
| Timor-Leste | Tetun | Studio Tilo Kitchen, Football pitch, Mopi With Parents And Phone, Mopi Scrolling, Mopi Skeptical | Zito, Nelson | **Post story shows grooming signs: add a localised helpline/referral note before release**; Tetun needs native review (orthography) |


## Open items
- Native review of every local-language string (course lines and story lines), all translated by Claude.
- Local-language voice-over (paused); the audio menu offers English only until it exists.
- Studio render requests where a scene is a stand-in: basketball court (PH), classroom (LA, VN), temple wall (LA), older grandparent figures (LA, TL).
