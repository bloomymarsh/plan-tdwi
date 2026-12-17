# PLAN TDWI · course demos

Demo builds of the Digital You teen course (TDWI), hosted on GitHub Pages. No LMS tracking.

- `index.html` – list of demos
- `m<module>/<country>/` – one end-to-end demo per module and country
  - `index.html` – launcher: plays `pretest/` → `lesson/` → `posttest/`, full screen, with a bottom player bar for captions (CC), audio language, previous/next part and full screen
  - `pretest/`, `lesson/`, `posttest/` – the Storyline web-object builds, unchanged

The launcher provides a stand-in `GetPlayer()` so the web objects run outside Articulate Storyline. It only routes the `PretestExit`, `LessonExit` and `PosttestExit` variables to the next part. No xAPI is sent, because no LRS endpoint is passed.

Jump to a part: `m0/th/?part=2` (1 = pre-test, 2 = lesson, 3 = post-test).

To add a module: copy the three web-object folders into `m<N>/<country>/`, copy `m0/th/index.html`, update its title, and link it from the root `index.html`.
