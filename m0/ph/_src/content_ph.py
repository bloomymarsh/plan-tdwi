"""Philippines (m0/ph) content: stories, knowledge question, feedback and the lesson activities built on the story.
Source: agreed contextualized story table (Philippines row). Story, question and feedback text are verbatim from the table.
Lesson activity wording (rings notes, mark cards, plan example), the overlay cards and the names Bea, JM and Paolo are an ID
adaptation of the Philippines story; they need review by the ID lead and the Philippines country team.
Pictures reuse existing Mopi/Tilo scenes and studio renders with local edits (scenes.py). Lesson st1 shows a field, not a
basketball court (no court render exists): the card names the tryouts. Filipino translations by Claude; native review needed."""

PRE_STORY = [
    "Tilo, 14, lives with her Lola in [Iloilo] while her parents work overseas. Every Sunday they video-call, and her mother always asks about school.",
    "During the week she scrolls through her classmates’ posts: new shoes, beach trips, dinners with both parents at the table.",
    "She archives her old photos and stops posting. At night she keeps scrolling, feeling like she has less than everyone.",
    "On Sunday her mother asks how she’s doing. “[Okay lang], Ma,” Tilo says, and smiles until the call ends.",
]
PRE_ALT = [
    "Tilo sits at her laptop in her room. Cards show: Home with Lola in Iloilo, and the Sunday video call with Mama asking: How’s school?",
    "Tilo lies on the sofa scrolling her phone. Cards show her classmates’ posts: new shoes, a beach trip, dinner with both parents.",
    "Tilo lies on her bed in a dark room at night, phone in hand. Cards say: old photos archived, and 12:40 am, still scrolling.",
    "Tilo at her laptop on the Sunday video call. Mama asks: How are you, anak? Tilo answers: Okay lang, Ma.",
]
PRE_IMG = {"s1": "pre_s1.png", "s2": "pre_s2.png", "s3": "pre_s3.png", "s4": "pre_s4.png"}
PRE_K = {
    "question": "What best explains what’s happening to Tilo?",
    "options": [
        "They’re just photos, so Tilo shouldn’t let others’ posts bother her.",
        "Social media is the real problem, so Tilo should delete her accounts.",
        "Family calls help, but comparing hurts and hiding it makes it worse.",
    ],
    "feedback": [
        ("Not quite", "Other people’s posts can still hurt.",
         "Tilo has stopped posting and lies awake scrolling. Comparing herself online is affecting how she feels offline."),
        ("Almost", "Look again: would deleting her accounts fix it?",
         "You spotted what’s hurting Tilo. But her phone is also how she stays close to her parents. Deleting everything wouldn’t change how she feels, and she’d still be hiding it."),
        ("That’s right!", "You saw how the pieces fit together.",
         "Good thinking. Calls with her parents support Tilo, while comparing herself to others wears her down, and hiding it keeps her parents from helping. Seeing this clearly is the first step to digital thriving."),
    ],
}

LESSON_STORY = [
    "Mopi, 16, lives in [Quezon City] and wants to make his school’s basketball team. He learns new drills from [YouTube].",
    "Every night he takes his phone to bed “just to check one thing.” One video autoplays into the next, and suddenly it’s past 1 am.",
    "At morning practice he misses easy shots, and the coach benches him. “I have no discipline,” Mopi tells himself.",
    "His mother says, “Just stop using the phone.” He deletes the app. Two days later, it’s back.",
]
LESSON_ALT = [
    "Mopi stands on a school field watching a drill video on his phone. Cards show: 📍 Quezon City, Philippines, basketball tryouts, and new drills on YouTube.",
    "Mopi lies on his bed at night scrolling his phone. Cards say: Next video in 3…, and 1:10 am.",
    "Mopi sits at his desk with his head in his hand. A card says: Benched at practice. Mopi thinks: I have no discipline.",
    "Mopi sits on the sofa with his phone while his mother leans over. She says: Just stop using the phone. Cards say: App deleted, and two days later, the app is back.",
]
LESSON_IMG = {"st1": "lesson_st1.png", "st2": "m0/th/lesson/img/st3.webp", "st3": "lesson_st3.png", "st4": "m0/th/lesson/img/st4.webp",
              "st5": "m0/th/lesson/img/st5.webp"}
RINGS_MOPI = {
    "me": "In Mopi’s case, he wants to make the team, but late nights leave him tired and he blames himself.",
    "people": "In Mopi’s case, his coach benches him, and his mother tells him to just stop using the phone.",
    "places": "In Mopi’s case, he takes his phone to bed, where one more video keeps him up past 1 am.",
    "platforms": "In Mopi’s case, YouTube teaches him drills, but autoplay rolls one video into the next.",
    "rules": "In Mopi’s case, deleting the app is the only rule at home, and it lasts two days.",
}
MARK_CARDS = [
    ("Basketball drills on YouTube", "star"), ("Learning new skills for tryouts", "star"), ("His mother notices he’s tired", "star"),
    ("Autoplay rolling into the next video", "bang"), ("Phone in bed past 1 am", "bang"), ("Missing easy shots at practice", "bang"),
]
PLAN_MOPI_PH = "e.g. Turn off autoplay and charge my phone outside my room"

POST_STORY = [
    "Mopi, 15, lives in [Davao] and plays [Mobile Legends] with his cousins after school. Winning together is the best part of his day.",
    "When they lose, random teammates spam the chat: “Noob.” “Uninstall.” One keeps messaging him after the match ends.",
    "Mopi starts playing alone late at night to “prove” himself. He snaps at his cousins when they invite him.",
    "His cousin asks what’s wrong. “Nothing. Just leave me alone,” Mopi says, and logs back in.",
]
POST_ALT = [
    "Mopi smiles, gaming with headphones on. Cards show: Squad with his cousins JM and Paolo, and Victory!",
    "Mopi sits at his desk with his face in his hands. Cards show the game chat: Noob. Uninstall. And a message from a stranger after the match.",
    "Mopi sits in a dark room late at night, playing on his phone. Cards say: 1:30 am, solo match, and his cousins’ invite declined.",
    "Mopi plays a game on a beanbag. His cousin asks: What’s wrong? Mopi says: Nothing. Just leave me alone.",
]
POST_IMG = {"s1": "m0/id/posttest/img/s1.webp", "s2": "m1/th/posttest/img/s3.webp", "s3": "m0/id/posttest/img/s3.webp", "s4": "post_s4.png"}
POST_K = {
    "question": "What best explains what’s happening to Mopi?",
    "options": [
        "It’s just trash talk in a game, so Mopi should brush it off and play.",
        "Online games are the real problem, so Mopi should quit playing them.",
        "Cousins help, but the insults hurt and pushing them away is worse.",
    ],
    "feedback": [
        ("Not quite", "Game chat can still hurt.",
         "The insults have Mopi playing alone at night and snapping at his cousins. What happens in the game is spilling into his real life."),
        ("Almost", "Look again: is the game the whole story?",
         "You spotted what’s hurting Mopi. But playing with his cousins is what he loves. Quitting would take that away, while blocking or muting the players would stop the insults."),
        ("That’s right!", "You saw how the pieces fit together.",
         "Good thinking. His cousins support Mopi, while the insults wear him down, and pushing them away leaves him alone with it. Seeing this clearly is the first step to digital thriving."),
    ],
}

PRE_OV = r'''[
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "🏠", msg: "Home with Lola · Iloilo", bg: "#F4F4F4" }, { icon: "📹", msg: "Sunday video call", big: 1, bg: "#F0E5F4", fg: "var(--P)" },
                                      { icon: "👩", who: "Mama", msg: "How’s school?" }]),
    ov => IDC(ov, 1240, 60, 620, .2, [{ av: "av_fah", who: "Bea", msg: "New shoes 👟" }, { icon: "🏖", msg: "Beach trip!", bg: "#E3F7FD" },
                                      { icon: "🍽", msg: "Dinner with Mom and Dad", bg: "#ECFAF7" }]),
    ov => IDC(ov, 1240, 60, 620, .3, [{ icon: "🗂", msg: "Old photos: archived", bg: "#F4F4F4" }, { icon: "🕐", msg: "12:40 am · still scrolling", big: 1, bg: "#F0E5F4", fg: "var(--P)" }]),
    ov => { IDC(ov, 1240, 60, 620, .3, [{ icon: "👩", who: "Mama", msg: "How are you, anak?", bg: "#F0E5F4" }]);
            IDC(ov, 1240, 290, 620, 1.6, [{ av: "av_tilo", who: "Tilo", msg: "Okay lang, Ma 🙂", bg: "#E3F7FD" }]); }
  ]'''
LESSON_OV = r'''[
    ov => { ov.appendChild(D(txt("div", "tagname", "left:430px;top:60px", "📍 Quezon City, Philippines"), .1));
            IDC(ov, 1260, 60, 600, .4, [{ icon: "🏀", msg: "Basketball tryouts", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { icon: "▶", msg: "New drills on YouTube", bg: "#ECFAF7" }]); },
    ov => IDC(ov, 1260, 60, 600, .2, [{ icon: "▶", msg: "Next video in 3…", bg: "#F4F4F4" }, { icon: "🕐", msg: "1:10 am", big: 1, bg: "#FFEBEE", fg: "#C62828" }]),
    ov => { IDC(ov, 1260, 60, 600, .3, [{ icon: "🏀", msg: "Benched at practice", big: 1, bg: "#FFEBEE", fg: "#C62828" }]);
            IDT(ov, 1200, 300, 660, 1.4, "“I have no discipline.”"); },
    ov => { IDC(ov, 1260, 60, 600, .3, [{ icon: "👩", who: "Mother", msg: "Just stop using the phone.", bg: "#F0E5F4" }]);
            IDC(ov, 1260, 290, 600, 1.6, [{ icon: "🗑", msg: "App deleted", bg: "#F4F4F4" }, { icon: "📲", msg: "2 days later: the app is back", bg: "#FFEBEE", fg: "#C62828" }]); },
    () => {}
  ]'''
POST_OV = r'''[
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "🎮", msg: "Squad: Mopi, JM, Paolo", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { av: "av_shone", who: "JM", msg: "One more match!" },
                                      { av: "av_bank2", who: "Paolo", msg: "Victory! 🏆" }]),
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "💬", msg: "Noob.", bg: "#FFEBEE", fg: "#C62828" }, { icon: "💬", msg: "Uninstall.", bg: "#FFEBEE", fg: "#C62828" },
                                      { icon: "✉️", who: "Stranger", msg: "Message after the match", bg: "#F4F4F4" }]),
    ov => IDC(ov, 1240, 60, 620, .3, [{ icon: "🕜", msg: "1:30 am · solo match", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { icon: "✖", msg: "Invite from cousins: declined", bg: "#F4F4F4" }]),
    ov => { IDC(ov, 1240, 60, 620, .3, [{ av: "av_shone", who: "JM", msg: "What’s wrong?", bg: "#F0E5F4" }]);
            IDC(ov, 1240, 290, 620, 1.6, [{ av: "mopi", who: "Mopi", msg: "Nothing. Just leave me alone.", bg: "#E3F7FD" }]); }
  ]'''

COUNTRY = "Philippines"
COUNTRY_L = {"fil": "Pilipinas"}
FIL = {
    "Tilo, 14, lives with her Lola in [Iloilo] while her parents work overseas.": "Si Tilo, 14, ay nakatira kasama ang kanyang Lola sa [Iloilo] habang nagtatrabaho sa abroad ang kanyang mga magulang.",
    "Every Sunday they video-call, and her mother always asks about school.": "Tuwing Linggo, nagvi-video call sila, at laging tinatanong ng nanay niya ang tungkol sa school.",
    "During the week she scrolls through her classmates’ posts: new shoes, beach trips, dinners with both parents at the table.": "Sa loob ng linggo, nag-i-scroll siya sa mga post ng mga kaklase niya: bagong sapatos, beach trip, hapunang kasama ang parehong magulang sa mesa.",
    "She archives her old photos and stops posting.": "Ina-archive niya ang mga luma niyang litrato at tumigil na siyang mag-post.",
    "At night she keeps scrolling, feeling like she has less than everyone.": "Sa gabi, tuloy pa rin siya sa pag-scroll, pakiramdam niya ay mas kaunti ang mayroon siya kaysa sa lahat.",
    "On Sunday her mother asks how she’s doing.": "Pagdating ng Linggo, tinanong ng nanay niya kung kumusta siya.",
    "“[Okay lang], Ma,” Tilo says, and smiles until the call ends.": "“[Okay lang], Ma,” sabi ni Tilo, at nakangiti siya hanggang matapos ang tawag.",
    "Tilo sits at her laptop in her room.": "Nakaupo si Tilo sa harap ng laptop sa kuwarto niya.",
    "Cards show: Home with Lola in Iloilo, and the Sunday video call with Mama asking: How’s school?": "Ipinapakita ng mga card: Sa bahay kasama si Lola sa Iloilo, at ang video call tuwing Linggo kung saan nagtatanong si Mama: Kumusta ang school?",
    "Tilo lies on the sofa scrolling her phone.": "Nakahiga si Tilo sa sofa at nag-i-scroll sa phone niya.",
    "Cards show her classmates’ posts: new shoes, a beach trip, dinner with both parents.": "Ipinapakita ng mga card ang mga post ng kaklase niya: bagong sapatos, beach trip, hapunang kasama ang parehong magulang.",
    "Tilo lies on her bed in a dark room at night, phone in hand.": "Nakahiga si Tilo sa kama sa madilim na kuwarto sa gabi, hawak ang phone.",
    "Cards say: old photos archived, and 12:40 am, still scrolling.": "Sabi ng mga card: naka-archive na ang lumang litrato, at 12:40 am, nag-i-scroll pa rin.",
    "Tilo at her laptop on the Sunday video call.": "Si Tilo sa harap ng laptop habang nasa video call tuwing Linggo.",
    "Mama asks: How are you, anak?": "Tanong ni Mama: Kumusta ka, anak?",
    "Tilo answers: Okay lang, Ma.": "Sagot ni Tilo: Okay lang, Ma.",
    "What best explains what’s happening to Tilo?": "Ano ang pinakamahusay na paliwanag sa nangyayari kay Tilo?",
    "They’re just photos, so Tilo shouldn’t let others’ posts bother her.": "Mga litrato lang iyon, kaya hindi dapat magpaapekto si Tilo sa post ng iba.",
    "Social media is the real problem, so Tilo should delete her accounts.": "Social media ang tunay na problema, kaya dapat burahin ni Tilo ang mga account niya.",
    "Family calls help, but comparing hurts and hiding it makes it worse.": "Nakatutulong ang tawag ng pamilya, pero masakit ang pagkukumpara at lalong lumalala sa pagtatago.",
    "Other people’s posts can still hurt.": "Puwede pa ring makasakit ang post ng ibang tao.",
    "Tilo has stopped posting and lies awake scrolling.": "Tumigil nang mag-post si Tilo at gising siyang nakahiga habang nag-i-scroll.",
    "Comparing herself online is affecting how she feels offline.": "Ang pagkukumpara niya sa sarili online ay nakaaapekto sa nararamdaman niya offline.",
    "Look again: would deleting her accounts fix it?": "Tingnan ulit: maaayos ba ito kung buburahin niya ang mga account niya?",
    "You spotted what’s hurting Tilo.": "Napansin mo kung ano ang nakasasakit kay Tilo.",
    "But her phone is also how she stays close to her parents.": "Pero ang phone din niya ang paraan para manatiling malapit sa mga magulang niya.",
    "Deleting everything wouldn’t change how she feels, and she’d still be hiding it.": "Hindi mababago ng pagbura sa lahat ang nararamdaman niya, at itinatago pa rin niya ito.",
    "Calls with her parents support Tilo, while comparing herself to others wears her down, and hiding it keeps her parents from helping.": "Sinusuportahan si Tilo ng mga tawag ng magulang niya, habang pinanghihina siya ng pagkukumpara sa iba, at dahil itinatago niya ito, hindi siya matulungan ng mga magulang niya.",
    "Mopi, 16, lives in [Quezon City] and wants to make his school’s basketball team.": "Si Mopi, 16, ay nakatira sa [Quezon City] at gustong makapasok sa basketball team ng school nila.",
    "He learns new drills from [YouTube].": "Natututo siya ng mga bagong drill sa [YouTube].",
    "Every night he takes his phone to bed “just to check one thing.”": "Gabi-gabi, dinadala niya ang phone sa kama “para tumingin lang ng isang bagay.”",
    "One video autoplays into the next, and suddenly it’s past 1 am.": "Kusang sumusunod ang isang video sa kasunod, at bigla na lang lampas na ng 1 am.",
    "At morning practice he misses easy shots, and the coach benches him.": "Sa practice kinaumagahan, sablay siya sa madadaling tira, at pinaupo siya ng coach sa bench.",
    "“I have no discipline,” Mopi tells himself.": "“Wala akong disiplina,” sabi ni Mopi sa sarili.",
    "His mother says, “Just stop using the phone.”": "Sabi ng nanay niya, “Tigilan mo na lang ang phone.”",
    "He deletes the app.": "Binura niya ang app.",
    "Two days later, it’s back.": "Pagkalipas ng dalawang araw, nandiyan na ulit ito.",
    "Mopi stands on a school field watching a drill video on his phone.": "Nakatayo si Mopi sa field ng school habang nanonood ng drill video sa phone niya.",
    "Cards show: 📍 Quezon City, Philippines, basketball tryouts, and new drills on YouTube.": "Ipinapakita ng mga card: 📍 Quezon City, Pilipinas, basketball tryouts, at mga bagong drill sa YouTube.",
    "Mopi lies on his bed at night scrolling his phone.": "Nakahiga si Mopi sa kama sa gabi at nag-i-scroll sa phone niya.",
    "Cards say: Next video in 3…, and 1:10 am.": "Sabi ng mga card: Susunod na video sa 3…, at 1:10 am.",
    "Mopi sits at his desk with his head in his hand.": "Nakaupo si Mopi sa mesa niya, nakapatong ang ulo sa kamay.",
    "A card says: Benched at practice.": "Sabi ng isang card: Naka-bench sa practice.",
    "Mopi thinks: I have no discipline.": "Naisip ni Mopi: Wala akong disiplina.",
    "Mopi sits on the sofa with his phone while his mother leans over.": "Nakaupo si Mopi sa sofa hawak ang phone habang nakadungaw ang nanay niya.",
    "She says: Just stop using the phone.": "Sabi niya: Tigilan mo na lang ang phone.",
    "Cards say: App deleted, and two days later, the app is back.": "Sabi ng mga card: Binura ang app, at pagkalipas ng dalawang araw, nandiyan na ulit ang app.",
    "In Mopi’s case, he wants to make the team, but late nights leave him tired and he blames himself.": "Sa kaso ni Mopi, gusto niyang makapasok sa team, pero napapagod siya sa puyat at sinisisi niya ang sarili.",
    "In Mopi’s case, his coach benches him, and his mother tells him to just stop using the phone.": "Sa kaso ni Mopi, ibinangko siya ng coach, at sinabihan siya ng nanay niya na tigilan na lang ang phone.",
    "In Mopi’s case, he takes his phone to bed, where one more video keeps him up past 1 am.": "Sa kaso ni Mopi, dinadala niya ang phone sa kama, kung saan pinupuyat siya ng isa pang video lampas 1 am.",
    "In Mopi’s case, YouTube teaches him drills, but autoplay rolls one video into the next.": "Sa kaso ni Mopi, tinuturuan siya ng YouTube ng mga drill, pero sunod-sunod na nagpe-play ang mga video dahil sa autoplay.",
    "In Mopi’s case, deleting the app is the only rule at home, and it lasts two days.": "Sa kaso ni Mopi, ang pagbura sa app lang ang patakaran sa bahay, at dalawang araw lang itong tumagal.",
    "Basketball drills on YouTube": "Mga basketball drill sa YouTube", "Learning new skills for tryouts": "Pag-aaral ng bagong skills para sa tryouts",
    "His mother notices he’s tired": "Napapansin ng nanay niya na pagod siya", "Autoplay rolling into the next video": "Autoplay na tuloy-tuloy sa susunod na video",
    "Phone in bed past 1 am": "Phone sa kama lampas 1 am", "Missing easy shots at practice": "Sablay sa madadaling tira sa practice",
    "e.g. Turn off autoplay and charge my phone outside my room": "hal. I-off ang autoplay at i-charge ang phone sa labas ng kuwarto ko",
    "Mopi, 15, lives in [Davao] and plays [Mobile Legends] with his cousins after school.": "Si Mopi, 15, ay nakatira sa [Davao] at naglalaro ng [Mobile Legends] kasama ang mga pinsan niya pagkatapos ng klase.",
    "Winning together is the best part of his day.": "Ang sabay-sabay na pananalo ang pinakamasayang bahagi ng araw niya.",
    "When they lose, random teammates spam the chat: “Noob.” “Uninstall.”": "Kapag natatalo sila, ini-spam ng mga random na kakampi ang chat: “Noob.” “Uninstall.”",
    "When they lose, random teammates spam the chat: “Noob.”": "Kapag natatalo sila, ini-spam ng mga random na kakampi ang chat: “Noob.”",
    "“Uninstall.”": "“Uninstall.”",
    "One keeps messaging him after the match ends.": "May isang patuloy na nagme-message sa kanya kahit tapos na ang laban.",
    "Mopi starts playing alone late at night to “prove” himself.": "Nagsimulang maglaro nang mag-isa si Mopi hanggang hatinggabi para “patunayan” ang sarili.",
    "He snaps at his cousins when they invite him.": "Nasisinghalan niya ang mga pinsan niya kapag inaaya siya.",
    "His cousin asks what’s wrong.": "Tinanong siya ng pinsan niya kung ano ang problema.",
    "“Nothing.": "“Wala.",
    "Just leave me alone,” Mopi says, and logs back in.": "Hayaan mo na lang ako,” sabi ni Mopi, at nag-log in ulit.",
    "Mopi smiles, gaming with headphones on.": "Nakangiti si Mopi habang naglalaro na may headphones.",
    "Cards show: Squad with his cousins JM and Paolo, and Victory!": "Ipinapakita ng mga card: Squad kasama ang mga pinsan niyang sina JM at Paolo, at Victory!",
    "Mopi sits at his desk with his face in his hands.": "Nakaupo si Mopi sa mesa niya, nakatakip ang mukha sa mga kamay.",
    "Cards show the game chat: Noob.": "Ipinapakita ng mga card ang game chat: Noob.",
    "Uninstall.": "Uninstall.",
    "And a message from a stranger after the match.": "At isang message mula sa estranghero pagkatapos ng laban.",
    "Mopi sits in a dark room late at night, playing on his phone.": "Nakaupo si Mopi sa madilim na kuwarto nang hatinggabi, naglalaro sa phone niya.",
    "Cards say: 1:30 am, solo match, and his cousins’ invite declined.": "Sabi ng mga card: 1:30 am, solo match, at tinanggihan ang imbitasyon ng mga pinsan niya.",
    "Mopi plays a game on a beanbag.": "Naglalaro si Mopi habang nakaupo sa beanbag.",
    "His cousin asks: What’s wrong?": "Tanong ng pinsan niya: Ano’ng problema?",
    "Mopi says: Nothing.": "Sabi ni Mopi: Wala.",
    "Just leave me alone.": "Hayaan mo na lang ako.",
    "What best explains what’s happening to Mopi?": "Ano ang pinakamahusay na paliwanag sa nangyayari kay Mopi?",
    "It’s just trash talk in a game, so Mopi should brush it off and play.": "Trash talk lang iyon sa laro, kaya dapat balewalain na lang ni Mopi at maglaro.",
    "Online games are the real problem, so Mopi should quit playing them.": "Online games ang tunay na problema, kaya dapat tumigil na si Mopi sa paglalaro.",
    "Cousins help, but the insults hurt and pushing them away is worse.": "Nakatutulong ang mga pinsan, pero masakit ang insulto at mas malala ang paglayo sa kanila.",
    "Game chat can still hurt.": "Puwede pa ring makasakit ang game chat.",
    "The insults have Mopi playing alone at night and snapping at his cousins.": "Dahil sa mga insulto, mag-isang naglalaro si Mopi sa gabi at nasisinghalan ang mga pinsan niya.",
    "What happens in the game is spilling into his real life.": "Ang nangyayari sa laro ay umaabot na sa totoong buhay niya.",
    "Look again: is the game the whole story?": "Tingnan ulit: ang laro ba ang buong kuwento?",
    "You spotted what’s hurting Mopi.": "Napansin mo kung ano ang nakasasakit kay Mopi.",
    "But playing with his cousins is what he loves.": "Pero gustong-gusto niyang maglaro kasama ang mga pinsan niya.",
    "Quitting would take that away, while blocking or muting the players would stop the insults.": "Mawawala iyon kung titigil siya, samantalang mapapahinto ang mga insulto kung iba-block o imu-mute niya ang mga player.",
    "His cousins support Mopi, while the insults wear him down, and pushing them away leaves him alone with it.": "Sinusuportahan si Mopi ng mga pinsan niya, habang pinanghihina siya ng mga insulto, at ang paglayo sa kanila ay nag-iiwan sa kanyang mag-isa rito.",
    "🏠": "🏠", "Home with Lola · Iloilo": "Sa bahay kasama si Lola · Iloilo", "Sunday video call": "Video call tuwing Linggo", "Mama": "Mama",
    "How’s school?": "Kumusta ang school?", "Bea": "Bea", "New shoes 👟": "Bagong sapatos 👟", "Beach trip!": "Beach trip!",
    "Dinner with Mom and Dad": "Hapunan kasama sina Mommy at Daddy", "Old photos: archived": "Lumang litrato: naka-archive",
    "12:40 am · still scrolling": "12:40 am · nag-i-scroll pa rin", "How are you, anak?": "Kumusta ka, anak?", "Okay lang, Ma 🙂": "Okay lang, Ma 🙂",
    "📍 Quezon City, Philippines": "📍 Quezon City, Pilipinas", "Basketball tryouts": "Basketball tryouts", "New drills on YouTube": "Bagong drill sa YouTube",
    "Next video in 3…": "Susunod na video sa 3…", "1:10 am": "1:10 am", "Benched at practice": "Naka-bench sa practice",
    "“I have no discipline.”": "“Wala akong disiplina.”", "Just stop using the phone.": "Tigilan mo na lang ang phone.", "App deleted": "Binura ang app",
    "2 days later: the app is back": "Pagkalipas ng 2 araw: nandiyan na ulit ang app", "Squad: Mopi, JM, Paolo": "Squad: Mopi, JM, Paolo", "JM": "JM",
    "One more match!": "Isa pang laban!", "Paolo": "Paolo", "Victory! 🏆": "Victory! 🏆", "Noob.": "Noob.", "Stranger": "Estranghero",
    "Message after the match": "Message pagkatapos ng laban", "1:30 am · solo match": "1:30 am · solo match",
    "Invite from cousins: declined": "Imbitasyon ng mga pinsan: tinanggihan", "What’s wrong?": "Ano’ng problema?",
    "Nothing. Just leave me alone.": "Wala. Hayaan mo na lang ako.",
}
LOCAL = {"fil": FIL}
VO_QUOTES = {"pretest": {"story4": ["af_sky", 0.98]}, "posttest": {"story4": ["am_puck", 0.98]}}


# revision 1 (ID draft from the agreed story; needs review by the ID lead and the country team)
WEB_NOTES = {
    "school": "He wants to make his school’s basketball team, and the coach benches him when he misses easy shots.",
    "people": "His coach and his mother want him to do well, but his mother just tells him to stop using the phone.",
    "rules": "Deleting the app is the only rule at home, and it lasts two days.",
    "phone": "YouTube teaches him new drills, but autoplay rolls one video into the next.",
    "home": "At night, he takes his phone to bed “just to check one thing.”"
}
VALS_THOUGHTS = ["“I feel proud when I learn a new drill.”", "“I feel tired at morning practice.”"]
LOCAL.setdefault('fil', {}).update({
    "He wants to make his school’s basketball team, and the coach benches him when he misses easy shots.": "Gusto niyang makapasok sa basketball team ng school, at bine-bench siya ng coach kapag nami-miss niya ang madadaling tira.",
    "His coach and his mother want him to do well, but his mother just tells him to stop using the phone.": "Gusto ng coach at ng nanay niya na gumaling siya, pero sinasabi lang ng nanay niya na tumigil na siya sa paggamit ng phone.",
    "Deleting the app is the only rule at home, and it lasts two days.": "Ang pagbura ng app ang tanging rule sa bahay, at dalawang araw lang ito tumatagal.",
    "YouTube teaches him new drills, but autoplay rolls one video into the next.": "Tinuturuan siya ng YouTube ng mga bagong drill, pero dinudugtong ng autoplay ang isang video sa susunod.",
    "At night, he takes his phone to bed “just to check one thing.”": "Sa gabi, dinadala niya ang phone sa kama “para i-check lang ang isang bagay.”",
    "“I feel proud when I learn a new drill.”": "“Proud ako kapag may natututunan akong bagong drill.”",
    "“I feel tired at morning practice.”": "“Pagod ako sa morning practice.”"
})
