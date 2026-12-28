# PLAN TDWI · course demos

Demo builds of the Digital You teen course (TDWI), hosted on GitHub Pages. No LMS tracking.

- `index.html` – list of demos
- `m<module>/<country>/` – one end-to-end demo per module and country
  - `index.html` – launcher: plays `pretest/` → `lesson/` → `posttest/`, full screen, with a bottom player bar for captions (CC), audio language, previous/next part and full screen
  - `pretest/`, `lesson/`, `posttest/` – the Storyline web-object builds, unchanged

Player bar: Language (English / ไทย), CC on/off, Audio on/off, Results (CSV / JSON), previous/next part, full screen. Captions and audio always follow the chosen language.

Course behaviour in this demo:
- Language: every on-screen text switches between English and Thai. Thai comes from the same table the Thai captions and voice-over use (`tr_extra.js` adds lines that table lacked).
- Navigation: every lesson screen can be skipped and revisited. The pre-test and post-test allow this after the first take.
- Post-test: picking the score-0 answer to the knowledge question means the requirement is not met. The result screen shows the score with Back to course, Try again and Back to Digital You. Try again is always offered, so retakes are unlimited. Only the first and the latest attempt are kept, each with K, A, P and Total, plus their average.
- Results (Storyline variables, JSON text): pre-test `PreResults` = `{K, A, P, Total}`; lesson `ContentResults` = `{Diamond}`; post-test `PostResults` = `{"First": {K, A, P, Total}, "Last": {…}, "Post Avg.": {…}}`, also as single variables `PostFirstK` … `PostAvgTotal`. The per-attempt variables (`K_pts`, `A_pts`, `P_pts`, `totalpretest`, `totalscore`, `K_post`, `A_post`, `P_post`, `totalposttest`) are still set.
- Keyboard: Tab moves top-left to bottom-right through the screen (or the open dialog), then on to the player bar.

Source of the changes: `m0/th/_src/` (`patch.py` rebuilds the three `index.html` files from the original builds; `addon.js`; Thai additions in `tr_extra_*.json`).

The launcher provides a stand-in `GetPlayer()` so the web objects run outside Articulate Storyline. It routes `PretestExit`, `LessonExit`, `PosttestExit` and `PosttestBackToCourse`, and passes `ContentLang`, `CCLang` and `AudioLang` to the pages. No xAPI is sent, because no LRS endpoint is passed.

Jump to a part: `m0/th/?part=2` (1 = pre-test, 2 = lesson, 3 = post-test).

To add a module: copy the three web-object folders into `m<N>/<country>/`, copy `m0/th/index.html`, update its title, and link it from the root `index.html`.
