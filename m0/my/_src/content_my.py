"""Malaysia (m0/my) content: stories, knowledge question, feedback and the lesson activities built on the story.
Source: agreed contextualized story table (Malaysia row, 23 Dec). Story, question and feedback text are verbatim from the table.
Lesson activity wording (rings notes, mark cards, plan example), the overlay cards and the names Aisyah, Amir and Hafiz
are an ID adaptation of the Malaysia story; they need review by the ID lead and the Malaysia country team.
Pictures reuse existing Mopi/Tilo scenes from m0/th, m0/id and m0/br, with local crops and night grades (scenes/).
Status: storyboard build. No Bahasa Melayu translation of the Malaysia story lines yet and no voice-over (VO paused)."""

PRE_STORY = [
    "Tilo, 15, is in Form 3 in [Selangor]. She has low vision. At home, her phone reads her notes aloud and zooms in on photos of the whiteboard her friends send.",
    "At school, phones must stay in bags during lessons. Tilo hasn’t told her teachers that her phone helps her see the board. She doesn’t want to look different.",
    "So she squints at the board and copies from her deskmate. In group work with printed cards, she stays quiet and lets others answer.",
    "After class her friend asks why she never speaks up anymore. “It’s fine. I don’t want special treatment,” Tilo says.",
]
PRE_ALT = [
    "Tilo sits on her bed with her phone. Cards show: Read aloud is on, and a zoomed-in photo of the whiteboard from her friend Aisyah.",
    "Tilo sits alone at a school table in a hoodie. A card says: Phones stay in bags during lessons. Tilo thinks: I don’t want to look different.",
    "Close-up of Tilo squinting in class. Cards say: copying from her deskmate, and group work with printed cards.",
    "Tilo at home after school. Her friend asks: Why don’t you speak up anymore? Tilo answers: It’s fine. I don’t want special treatment.",
]
PRE_IMG = {"s1": "m0/th/pretest/img/s1.webp", "s2": "m0/id/pretest/img/s3.webp", "s3": "pre_s3.png", "s4": "m0/th/pretest/img/s3.webp"}
PRE_K = {
    "question": "What best explains what’s happening to Tilo?",
    "options": [
        "The rule is the same for everyone, so Tilo just needs to try harder.",
        "Phones are the real problem, so Tilo should leave hers at home now.",
        "Her phone helps, but the rule blocks her and she keeps it hidden.",
    ],
    "feedback": [
        ("Not quite", "Trying harder won’t fix this.",
         "Tilo’s phone is how she reads. Without it she can’t see the board and goes silent in class. That’s a barrier, not a lack of effort."),
        ("Almost", "Look again: would leaving the phone at home fix it?",
         "You spotted the problem. But the phone is what lets Tilo learn. Leaving it at home would cut her off from her notes completely."),
        ("That’s right!", "You saw how the pieces fit together.",
         "Good thinking. Her phone and her friends support Tilo, while the phone rule blocks her from learning, and staying quiet means no teacher can make an exception. Seeing this clearly is the first step to digital thriving."),
    ],
}

LESSON_STORY = [
    "Mopi, 16, lives in [Penang] and has exams in two months. He and his friends all download the same focus-timer app: 25 minutes of study, then a 5-minute break.",
    "The study part works. But every break he opens [TikTok], and 5 minutes turns into 40.",
    "By midnight his eyes are sore, his head aches, and half his revision is still undone.",
    "His mother sees his light still on. “Still studying?” “Almost done,” Mopi says. The break timer ran out half an hour ago.",
]
LESSON_ALT = [
    "Mopi smiles at his laptop at his desk. Cards show: 📍 Penang, Malaysia, exams in 2 months, and a focus timer: 25 minutes study, 5 minutes break.",
    "Mopi lies on his bed scrolling his phone. Cards say: Break 5:00, and 40 minutes on TikTok.",
    "At night, Mopi sits at his desk scrolling his phone while his laptop stays on. Cards say: 12:00 am, sore eyes and headache, revision half done.",
    "At night, Mopi sits on the sofa with his phone while his mother stands behind him. She asks: Still studying? Mopi says: Almost done.",
]
LESSON_IMG = {"st1": "m0/th/lesson/img/st5.webp", "st2": "m0/th/lesson/img/st3.webp", "st3": "m0/br/_src/scenes/lesson_st3.png",
              "st4": "lesson_st4.png", "st5": "m0/th/lesson/img/st5.webp"}
LESSON_BRIDGE_ALT = None
RINGS_MOPI = {
    "me": "In Mopi’s case, the focus timer helps him study, but break-time scrolling leaves him with sore eyes, headaches and revision undone.",
    "people": "In Mopi’s case, his friends use the same study app, and his mother checks in, but he tells her he’s almost done.",
    "places": "In Mopi’s case, he studies at his desk at home, where his phone sits right beside his revision.",
    "platforms": "In Mopi’s case, TikTok keeps playing after his 5-minute break, so 5 minutes turns into 40.",
    "rules": "In Mopi’s case, exam pressure sets the pace, but nobody has agreed when his phone goes away at night.",
}
MARK_CARDS = [
    ("Focus timer for 25-minute study blocks", "star"), ("Same study app as his friends", "star"), ("Study part of the timer works", "star"),
    ("TikTok during every break", "bang"), ("5-minute break turns into 40", "bang"), ("Sore eyes and headache at midnight", "bang"),
]
PLAN_MOPI_PH = "e.g. Put my phone in another room during each break"

POST_STORY = [
    "Mopi, 15, lives in [Johor Bahru] and plays futsal with his friends. Their [Telegram] group shares match plans and funny clips.",
    "Lately someone keeps posting real accident videos, uncensored. The others react with shocked emojis, so Mopi watches too.",
    "At night the clips replay in his head, and he can’t sleep. He mutes the group, but doesn’t leave it.",
    "His father asks why he looks so tired. “Exams,” Mopi says. He doesn’t want to be the one who can’t handle a video.",
]
POST_ALT = [
    "Mopi sits on his bed smiling at his phone. Futsal group chat: Amir: Futsal Saturday, 5 pm? Hafiz: Count me in! Mopi: On my way!",
    "Close-up of Mopi looking shocked at his phone. A card says: Video, viewer discretion, with shocked emoji reactions.",
    "Mopi sits in a dark room late at night, phone in hand. Cards say: 1:40 am, still awake, and Group muted.",
    "At night, Mopi sits on the sofa while his father stands behind him. His father asks: Why do you look so tired? Mopi says: Exams.",
]
POST_IMG = {"s1": "m0/id/posttest/img/s1.webp", "s2": "m0/id/posttest/img/s2.webp", "s3": "m0/id/posttest/img/s3.webp", "s4": "m0/br/_src/scenes/lesson_st4.png"}
POST_K = {
    "question": "What best explains what’s happening to Mopi?",
    "options": [
        "They’re only videos online, so Mopi should toughen up and ignore them.",
        "The group chat is the real problem, so Mopi should quit it right away.",
        "Friends help, but the gory videos upset him and he keeps it quiet.",
    ],
    "feedback": [
        ("Not quite", "What you see online can stay with you.",
         "The videos are costing Mopi his sleep and his focus. Being upset by graphic videos isn’t weakness; it’s a normal reaction."),
        ("Almost", "Look again: is the group the whole story?",
         "You spotted what’s hurting Mopi. But the group is also how he plans futsal with his friends. Quitting would cut that off and still leave him alone with what he saw."),
        ("That’s right!", "You saw how the pieces fit together.",
         "Good thinking. His futsal friends support Mopi, while the gory videos upset him, and keeping it to himself makes it harder. Seeing this clearly is the first step to digital thriving."),
    ],
}

PRE_OV = r'''[
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "🔊", msg: "Read aloud: on", big: 1, bg: "#F0E5F4", fg: "var(--P)" },
                                      { av: "av_fah", who: "Aisyah", msg: "Photo of the whiteboard 📷" }, { icon: "🔍", msg: "Zoom 300%", bg: "#E3F7FD" }]),
    ov => { IDC(ov, 1240, 60, 620, .2, [{ icon: "🎒", msg: "Phones stay in bags during lessons", big: 1, bg: "#FFEBEE", fg: "#C62828" }]);
            IDT(ov, 1180, 330, 700, 1.8, "“I don’t want to look different.”"); },
    ov => IDC(ov, 1240, 60, 620, .3, [{ icon: "👀", msg: "Copying from her deskmate", bg: "#F4F4F4" }, { icon: "🃏", msg: "Group work: printed cards", bg: "#F4F4F4" }]),
    ov => { IDC(ov, 1240, 60, 620, .3, [{ av: "av_fah", who: "Aisyah", msg: "Why don’t you speak up anymore?", bg: "#F0E5F4" }]);
            IDC(ov, 1240, 300, 620, 1.6, [{ av: "av_tilo", who: "Tilo", msg: "It’s fine. I don’t want special treatment.", bg: "#E3F7FD" }]); }
  ]'''
LESSON_OV = r'''[
    ov => { ov.appendChild(D(txt("div", "tagname", "left:430px;top:60px", "📍 Penang, Malaysia"), .1));
            IDC(ov, 1260, 60, 600, .4, [{ icon: "📅", msg: "Exams in 2 months", bg: "#FFEBEE", fg: "#C62828" }, { icon: "⏱", msg: "Focus timer: 25 min study · 5 min break", big: 1, bg: "#F0E5F4", fg: "var(--P)" }]); },
    ov => IDC(ov, 1260, 60, 600, .2, [{ icon: "⏱", msg: "Break 5:00", bg: "#ECFAF7" }, { icon: "▶", msg: "40 minutes on TikTok", big: 1, bg: "#FFEBEE", fg: "#C62828" }]),
    ov => IDC(ov, 1260, 60, 600, .3, [{ icon: "🕛", msg: "12:00 am", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { icon: "😣", msg: "Sore eyes, headache", bg: "#F4F4F4" }, { icon: "📚", msg: "Revision: half done", bg: "#FFEBEE", fg: "#C62828" }]),
    ov => { IDC(ov, 1260, 60, 600, .3, [{ icon: "👩", who: "Mother", msg: "Still studying?", bg: "#F0E5F4" }]);
            IDC(ov, 1260, 290, 600, 1.6, [{ av: "head_mopi", who: "Mopi", msg: "Almost done.", bg: "#E3F7FD" }]); },
    () => {}
  ]'''
POST_OV = r'''[
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "⚽", msg: "Futsal group", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { av: "av_shone", who: "Amir", msg: "Futsal Saturday, 5 pm?" },
                                      { av: "av_bank2", who: "Hafiz", msg: "Count me in!" }, { av: "mopi", who: "Mopi", msg: "On my way!", bg: "#E3F7FD" }]),
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "⚠️", msg: "Video · viewer discretion", big: 1, bg: "#FFEBEE", fg: "#C62828" }, { icon: "😱", msg: "😱 😱 😱", bg: "#F4F4F4" }]),
    ov => IDC(ov, 1240, 60, 620, .3, [{ icon: "🕐", msg: "1:40 am · still awake", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { icon: "🔕", msg: "Group muted", bg: "#F4F4F4" }]),
    ov => { IDC(ov, 1240, 60, 620, .3, [{ icon: "👨", who: "Father", msg: "Why do you look so tired?", bg: "#F0E5F4" }]);
            IDC(ov, 1240, 290, 620, 1.6, [{ av: "mopi", who: "Mopi", msg: "Exams.", bg: "#E3F7FD" }]); }
  ]'''

COUNTRY = "Malaysia"
COUNTRY_L = {"ms": "Malaysia"}
# Bahasa Melayu for the Malaysia story lines (sentence level, so the voice-over can reuse them). Native review needed.
MS = {
    "Tilo, 15, is in Form 3 in [Selangor].": "Tilo, 15 tahun, berada di Tingkatan 3 di [Selangor].",
    "She has low vision.": "Dia mengalami penglihatan terhad.",
    "At home, her phone reads her notes aloud and zooms in on photos of the whiteboard her friends send.": "Di rumah, telefonnya membacakan nota dengan kuat dan membesarkan gambar papan putih yang dihantar oleh kawan-kawannya.",
    "At school, phones must stay in bags during lessons.": "Di sekolah, telefon mesti disimpan di dalam beg semasa waktu pelajaran.",
    "Tilo hasn’t told her teachers that her phone helps her see the board.": "Tilo belum memberitahu gurunya bahawa telefonnya membantunya melihat papan.",
    "She doesn’t want to look different.": "Dia tidak mahu kelihatan berbeza.",
    "So she squints at the board and copies from her deskmate.": "Jadi dia mengecilkan mata memandang papan dan menyalin daripada rakan semejanya.",
    "In group work with printed cards, she stays quiet and lets others answer.": "Dalam kerja berkumpulan dengan kad bercetak, dia diam dan membiarkan orang lain menjawab.",
    "After class her friend asks why she never speaks up anymore.": "Selepas kelas, kawannya bertanya mengapa dia tidak lagi bersuara.",
    "“It’s fine.": "“Tak apa.",
    "I don’t want special treatment,” Tilo says.": "Aku tak mahu layanan istimewa,” kata Tilo.",
    "Tilo sits on her bed with her phone.": "Tilo duduk di atas katil dengan telefonnya.",
    "Cards show: Read aloud is on, and a zoomed-in photo of the whiteboard from her friend Aisyah.": "Kad menunjukkan: Bacaan kuat dihidupkan, dan gambar papan putih yang dibesarkan daripada kawannya Aisyah.",
    "Tilo sits alone at a school table in a hoodie.": "Tilo duduk seorang diri di meja sekolah dengan baju berhud.",
    "A card says: Phones stay in bags during lessons.": "Satu kad menyatakan: Telefon disimpan di dalam beg semasa waktu pelajaran.",
    "Tilo thinks: I don’t want to look different.": "Tilo berfikir: Aku tak mahu kelihatan berbeza.",
    "Close-up of Tilo squinting in class.": "Gambar dekat Tilo mengecilkan mata di dalam kelas.",
    "Cards say: copying from her deskmate, and group work with printed cards.": "Kad menyatakan: menyalin daripada rakan semeja, dan kerja berkumpulan dengan kad bercetak.",
    "Tilo at home after school.": "Tilo di rumah selepas sekolah.",
    "Her friend asks: Why don’t you speak up anymore?": "Kawannya bertanya: Kenapa kau tak bersuara lagi?",
    "Tilo answers: It’s fine.": "Tilo menjawab: Tak apa.",
    "I don’t want special treatment.": "Aku tak mahu layanan istimewa.",
    "Mopi, 16, lives in [Penang] and has exams in two months.": "Mopi, 16 tahun, tinggal di [Pulau Pinang] dan akan menduduki peperiksaan dalam dua bulan.",
    "He and his friends all download the same focus-timer app: 25 minutes of study, then a 5-minute break.": "Dia dan kawan-kawannya memuat turun aplikasi pemasa fokus yang sama: 25 minit belajar, kemudian 5 minit rehat.",
    "The study part works.": "Bahagian belajar itu berkesan.",
    "But every break he opens [TikTok], and 5 minutes turns into 40.": "Tetapi setiap kali rehat dia membuka [TikTok], dan 5 minit menjadi 40.",
    "By midnight his eyes are sore, his head aches, and half his revision is still undone.": "Menjelang tengah malam matanya pedih, kepalanya sakit, dan separuh ulang kajinya masih belum siap.",
    "His mother sees his light still on.": "Ibunya nampak lampu biliknya masih menyala.",
    "“Still studying?”": "“Masih belajar?”",
    "“Almost done,” Mopi says.": "“Hampir siap,” kata Mopi.",
    "The break timer ran out half an hour ago.": "Pemasa rehat sudah tamat setengah jam yang lalu.",
    "Mopi smiles at his laptop at his desk.": "Mopi tersenyum memandang komputer ribanya di meja.",
    "Cards show: 📍 Penang, Malaysia, exams in 2 months, and a focus timer: 25 minutes study, 5 minutes break.": "Kad menunjukkan: 📍 Pulau Pinang, Malaysia, peperiksaan dalam 2 bulan, dan pemasa fokus: 25 minit belajar, 5 minit rehat.",
    "Mopi lies on his bed scrolling his phone.": "Mopi berbaring di atas katil sambil menatal telefonnya.",
    "Cards say: Break 5:00, and 40 minutes on TikTok.": "Kad menyatakan: Rehat 5:00, dan 40 minit di TikTok.",
    "At night, Mopi sits at his desk scrolling his phone while his laptop stays on.": "Pada waktu malam, Mopi duduk di meja sambil menatal telefonnya, manakala komputer ribanya masih terpasang.",
    "Cards say: 12:00 am, sore eyes and headache, revision half done.": "Kad menyatakan: 12.00 malam, mata pedih dan sakit kepala, ulang kaji separuh siap.",
    "At night, Mopi sits on the sofa with his phone while his mother stands behind him.": "Pada waktu malam, Mopi duduk di sofa dengan telefonnya sementara ibunya berdiri di belakangnya.",
    "She asks: Still studying?": "Ibunya bertanya: Masih belajar?",
    "Mopi says: Almost done.": "Mopi berkata: Hampir siap.",
    "Mopi, 15, lives in [Johor Bahru] and plays futsal with his friends.": "Mopi, 15 tahun, tinggal di [Johor Bahru] dan bermain futsal bersama kawan-kawannya.",
    "Their [Telegram] group shares match plans and funny clips.": "Kumpulan [Telegram] mereka berkongsi rancangan perlawanan dan klip lucu.",
    "Lately someone keeps posting real accident videos, uncensored.": "Sejak kebelakangan ini, seseorang asyik menghantar video kemalangan sebenar yang tidak ditapis.",
    "The others react with shocked emojis, so Mopi watches too.": "Yang lain memberi reaksi dengan emoji terkejut, jadi Mopi juga menontonnya.",
    "At night the clips replay in his head, and he can’t sleep.": "Pada waktu malam, klip itu berulang dalam kepalanya, dan dia tidak dapat tidur.",
    "He mutes the group, but doesn’t leave it.": "Dia membisukan kumpulan itu, tetapi tidak keluar daripadanya.",
    "His father asks why he looks so tired.": "Bapanya bertanya mengapa dia kelihatan begitu letih.",
    "“Exams,” Mopi says.": "“Peperiksaan,” kata Mopi.",
    "He doesn’t want to be the one who can’t handle a video.": "Dia tidak mahu menjadi orang yang tidak tahan menonton video.",
    "Mopi sits on his bed smiling at his phone.": "Mopi duduk di atas katil sambil tersenyum memandang telefonnya.",
    "Futsal group chat: Amir: Futsal Saturday, 5 pm?": "Sembang kumpulan futsal: Amir: Futsal hari Sabtu, pukul 5 petang?",
    "Hafiz: Count me in!": "Hafiz: Aku ikut!",
    "Mopi: On my way!": "Mopi: Aku datang!",
    "Close-up of Mopi looking shocked at his phone.": "Gambar dekat Mopi memandang telefonnya dengan terkejut.",
    "A card says: Video, viewer discretion, with shocked emoji reactions.": "Satu kad menyatakan: Video, budi bicara penonton, dengan reaksi emoji terkejut.",
    "Mopi sits in a dark room late at night, phone in hand.": "Mopi duduk di dalam bilik yang gelap pada lewat malam, telefon di tangan.",
    "Cards say: 1:40 am, still awake, and Group muted.": "Kad menyatakan: 1.40 pagi, masih berjaga, dan Kumpulan dibisukan.",
    "At night, Mopi sits on the sofa while his father stands behind him.": "Pada waktu malam, Mopi duduk di sofa sementara bapanya berdiri di belakangnya.",
    "His father asks: Why do you look so tired?": "Bapanya bertanya: Kenapa kamu nampak letih sangat?",
    "Mopi says: Exams.": "Mopi berkata: Peperiksaan.",
    "What best explains what’s happening to Tilo?": "Apakah yang paling tepat menerangkan apa yang berlaku kepada Tilo?",
    "The rule is the same for everyone, so Tilo just needs to try harder.": "Peraturan itu sama untuk semua orang, jadi Tilo hanya perlu berusaha lebih keras.",
    "Phones are the real problem, so Tilo should leave hers at home now.": "Telefon ialah masalah sebenar, jadi Tilo patut tinggalkan telefonnya di rumah.",
    "Her phone helps, but the rule blocks her and she keeps it hidden.": "Telefonnya membantu, tetapi peraturan menghalangnya dan dia merahsiakannya.",
    "Trying harder won’t fix this.": "Berusaha lebih keras tidak akan menyelesaikannya.",
    "Tilo’s phone is how she reads.": "Telefon Tilo ialah cara dia membaca.",
    "Without it she can’t see the board and goes silent in class.": "Tanpanya dia tidak dapat melihat papan dan menjadi senyap di dalam kelas.",
    "That’s a barrier, not a lack of effort.": "Itu satu halangan, bukan kurang usaha.",
    "Look again: would leaving the phone at home fix it?": "Lihat semula: adakah meninggalkan telefon di rumah akan menyelesaikannya?",
    "You spotted the problem.": "Kamu nampak masalahnya.",
    "But the phone is what lets Tilo learn.": "Tetapi telefon itulah yang membolehkan Tilo belajar.",
    "Leaving it at home would cut her off from her notes completely.": "Meninggalkannya di rumah akan memutuskan dia daripada notanya sama sekali.",
    "Her phone and her friends support Tilo, while the phone rule blocks her from learning, and staying quiet means no teacher can make an exception.": "Telefon dan kawan-kawannya menyokong Tilo, manakala peraturan telefon menghalangnya daripada belajar, dan berdiam diri bermakna tiada guru yang boleh memberi pengecualian.",
    "What best explains what’s happening to Mopi?": "Apakah yang paling tepat menerangkan apa yang berlaku kepada Mopi?",
    "They’re only videos online, so Mopi should toughen up and ignore them.": "Itu cuma video dalam talian, jadi Mopi patut lebih tabah dan abaikannya.",
    "The group chat is the real problem, so Mopi should quit it right away.": "Sembang kumpulan ialah masalah sebenar, jadi Mopi patut keluar dengan segera.",
    "Friends help, but the gory videos upset him and he keeps it quiet.": "Kawan membantu, tetapi video ngeri itu mengganggunya dan dia berdiam diri.",
    "What you see online can stay with you.": "Apa yang kamu lihat dalam talian boleh terus melekat dalam fikiran.",
    "The videos are costing Mopi his sleep and his focus.": "Video itu menjejaskan tidur dan tumpuan Mopi.",
    "Being upset by graphic videos isn’t weakness; it’s a normal reaction.": "Terganggu oleh video ganas bukan kelemahan; itu reaksi yang biasa.",
    "Look again: is the group the whole story?": "Lihat semula: adakah kumpulan itu keseluruhan ceritanya?",
    "You spotted what’s hurting Mopi.": "Kamu nampak apa yang menyakiti Mopi.",
    "But the group is also how he plans futsal with his friends.": "Tetapi kumpulan itu juga cara dia merancang futsal bersama kawan-kawannya.",
    "Quitting would cut that off and still leave him alone with what he saw.": "Keluar daripadanya akan memutuskan semua itu dan masih membiarkan dia seorang diri dengan apa yang dilihatnya.",
    "His futsal friends support Mopi, while the gory videos upset him, and keeping it to himself makes it harder.": "Kawan-kawan futsalnya menyokong Mopi, manakala video ngeri itu mengganggunya, dan memendamnya sendiri menjadikannya lebih sukar.",
    "In Mopi’s case, the focus timer helps him study, but break-time scrolling leaves him with sore eyes, headaches and revision undone.": "Bagi Mopi, pemasa fokus membantunya belajar, tetapi menatal semasa rehat menyebabkan matanya pedih, sakit kepala dan ulang kaji tidak siap.",
    "In Mopi’s case, his friends use the same study app, and his mother checks in, but he tells her he’s almost done.": "Bagi Mopi, kawan-kawannya menggunakan aplikasi belajar yang sama, dan ibunya bertanya khabar, tetapi dia memberitahu ibunya dia hampir siap.",
    "In Mopi’s case, he studies at his desk at home, where his phone sits right beside his revision.": "Bagi Mopi, dia belajar di meja di rumah, dan telefonnya berada betul-betul di sebelah bahan ulang kajinya.",
    "In Mopi’s case, TikTok keeps playing after his 5-minute break, so 5 minutes turns into 40.": "Bagi Mopi, TikTok terus bermain selepas rehat 5 minitnya, jadi 5 minit menjadi 40.",
    "In Mopi’s case, exam pressure sets the pace, but nobody has agreed when his phone goes away at night.": "Bagi Mopi, tekanan peperiksaan menentukan rentaknya, tetapi tiada sesiapa bersetuju bila telefonnya perlu disimpan pada waktu malam.",
    "Focus timer for 25-minute study blocks": "Pemasa fokus untuk sesi belajar 25 minit",
    "Same study app as his friends": "Aplikasi belajar yang sama dengan kawan-kawannya",
    "Study part of the timer works": "Bahagian belajar pemasa itu berkesan",
    "TikTok during every break": "TikTok pada setiap waktu rehat",
    "5-minute break turns into 40": "Rehat 5 minit menjadi 40",
    "Sore eyes and headache at midnight": "Mata pedih dan sakit kepala pada tengah malam",
    "e.g. Put my phone in another room during each break": "cth. Letak telefonku di bilik lain setiap kali rehat",
    "📍 Penang, Malaysia": "📍 Pulau Pinang, Malaysia",
    "“I don’t want to look different.”": "“Aku tak mahu kelihatan berbeza.”",
    "Read aloud: on": "Bacaan kuat: hidup", "Aisyah": "Aisyah", "Photo of the whiteboard 📷": "Gambar papan putih 📷", "Zoom 300%": "Zum 300%",
    "Phones stay in bags during lessons": "Telefon disimpan di dalam beg semasa waktu pelajaran",
    "Copying from her deskmate": "Menyalin daripada rakan semeja", "Group work: printed cards": "Kerja berkumpulan: kad bercetak",
    "Why don’t you speak up anymore?": "Kenapa kau tak bersuara lagi?", "It’s fine. I don’t want special treatment.": "Tak apa. Aku tak mahu layanan istimewa.",
    "Exams in 2 months": "Peperiksaan dalam 2 bulan", "Focus timer: 25 min study · 5 min break": "Pemasa fokus: 25 minit belajar · 5 minit rehat",
    "Break 5:00": "Rehat 5:00", "40 minutes on TikTok": "40 minit di TikTok", "12:00 am": "12.00 malam", "Sore eyes, headache": "Mata pedih, sakit kepala",
    "Revision: half done": "Ulang kaji: separuh siap", "Still studying?": "Masih belajar?", "Almost done.": "Hampir siap.",
    "Futsal group": "Kumpulan futsal", "Amir": "Amir", "Futsal Saturday, 5 pm?": "Futsal hari Sabtu, pukul 5 petang?", "Hafiz": "Hafiz",
    "Count me in!": "Aku ikut!", "On my way!": "Aku datang!", "Video · viewer discretion": "Video · budi bicara penonton",
    "1:40 am · still awake": "1.40 pagi · masih berjaga", "Group muted": "Kumpulan dibisukan", "Why do you look so tired?": "Kenapa kamu nampak letih sangat?", "Exams.": "Peperiksaan.",
}
LOCAL = {"ms": MS}
# English voice-over: quoted speech performed by a character voice (Kokoro voice, speed)
VO_QUOTES = {"pretest": {"story4": ["af_sky", 0.98]}, "posttest": {"story4": ["am_puck", 0.98]}}


# revision 1 (ID draft from the agreed story; needs review by the ID lead and the country team)
WEB_NOTES = {
    "school": "Exams are two months away, so school sets the pace of Mopi’s days.",
    "people": "His friends use the same study app, and his mother checks in on him at night.",
    "rules": "Exam pressure sets the pace, but nobody has agreed when his phone goes away at night.",
    "phone": "The focus timer helps him study, but TikTok keeps playing after every break.",
    "home": "At home, his phone sits right beside his revision."
}
VALS_THOUGHTS = ["“I feel good when the focus timer helps me study.”", "“My eyes hurt when I scroll past midnight.”"]
LOCAL.setdefault('ms', {}).update({
    "Exams are two months away, so school sets the pace of Mopi’s days.": "Peperiksaan tinggal dua bulan lagi, jadi sekolah menentukan rentak hari-hari Mopi.",
    "His friends use the same study app, and his mother checks in on him at night.": "Kawan-kawannya menggunakan aplikasi belajar yang sama, dan ibunya menjenguknya pada waktu malam.",
    "Exam pressure sets the pace, but nobody has agreed when his phone goes away at night.": "Tekanan peperiksaan menentukan rentak, tetapi tiada siapa yang bersetuju bila telefonnya perlu disimpan pada waktu malam.",
    "The focus timer helps him study, but TikTok keeps playing after every break.": "Pemasa fokus membantunya belajar, tetapi TikTok terus bermain selepas setiap rehat.",
    "At home, his phone sits right beside his revision.": "Di rumah, telefonnya terletak betul-betul di sebelah ulang kajinya.",
    "“I feel good when the focus timer helps me study.”": "“Aku rasa seronok bila pemasa fokus membantu aku belajar.”",
    "“My eyes hurt when I scroll past midnight.”": "“Mataku sakit bila aku skrol melepasi tengah malam.”"
})
