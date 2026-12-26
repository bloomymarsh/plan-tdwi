"""Singapore (m0/sg) content: stories, knowledge question, feedback and the lesson activities built on the story.
Source: agreed contextualized story table (Singapore row). Story, question and feedback text are verbatim from the table.
Pre-test and lesson stories have 3 slides; the post-test has 4 (as agreed). Lesson activity wording (rings notes, mark cards, plan
example), the overlay cards and the names Jia Hui, Ethan and Arif are an ID adaptation of the Singapore story; they need review by the
ID lead and the Singapore country team. Pictures reuse existing Mopi/Tilo scenes and studio renders with local edits (scenes.py).
Languages: English + Malay and English + Chinese (sg/ms, sg/zh); translations by Claude, native review needed."""

PRE_STORY = [
    "Tilo, 14, is in Secondary 2 in [Singapore] and plays in her school’s [CCA band]. She posts everyday moments to a close-friends story only her group can see.",
    "Phones stay off during school hours now. When she switches hers on after school, someone has screenshotted her video of herself singing and posted it in the class chat.",
    "Laughing emojis keep coming all evening. The next day she skips band practice, leaves the class chat, and tells no one why.",
]
PRE_ALT = [
    "Tilo sits on her bed with her phone. Cards show: CCA band, her close-friends story, and her friend Jia Hui replying: Love your voice!",
    "Close-up of Tilo looking shocked at her phone. Cards say: Phones off during school hours, and the class chat with a screenshot of her singing video and laughing emojis.",
    "Tilo sits on her bed in a dark room at night. Cards say: laughing emojis all evening, band practice skipped, and Tilo left the class chat.",
]
PRE_IMG = {"s1": "m0/th/pretest/img/s1.webp", "s2": "m0/th/pretest/img/s2.webp", "s3": "m0/br/_src/scenes/pre_s3.png"}
PRE_K = {
    "question": "What best explains what’s happening to Tilo?",
    "options": [
        "It was only a silly video, so Tilo should laugh along and move on.",
        "Posting is the real problem, so Tilo should stop sharing anything.",
        "Band helps, but the screenshot hurts and hiding it makes it worse.",
    ],
    "feedback": [
        ("Not quite", "A ‘silly’ post can still hurt.",
         "Tilo has left the class chat and skipped band practice. What happened online is affecting her real life."),
        ("Almost", "Look again: is posting the whole story?",
         "You spotted what’s hurting Tilo. But sharing with her close friends is how she connects. The problem is the person who screenshotted it, not Tilo."),
        ("That’s right!", "You saw how the pieces fit together.",
         "Good thinking. Her band friends support Tilo, while the screenshot hurts her, and telling no one means facing it alone. Seeing this clearly is the first step to digital thriving."),
    ],
}

LESSON_STORY = [
    "Mopi, 13, lives in [Singapore] with his father and older sister. His father works long hours and is on work chats late into the night.",
    "At dinner his father tells the kids to put their phones away. Then his own phone buzzes, and he checks it.",
    "“Why should we? You’re always on yours,” Mopi says. His sister laughs. His father goes quiet.",
]
LESSON_ALT = [
    "At night, Mopi sits on the sofa with his phone while his father stands behind him. Cards show: 📍 Singapore, 11:30 pm, and Dad’s work chat with 23 new messages.",
    "Mopi sits at the kitchen table with his phone. Cards say: Dad: Phones away at dinner, please. Then Dad’s phone buzzes, and he checks it.",
    "Close-up of Mopi in the kitchen, looking unimpressed. Mopi says: Why should we? You’re always on yours. His sister laughs. Dad says nothing.",
]
LESSON_IMG = {"st1": "m0/br/_src/scenes/lesson_st4.png", "st2": "lesson_st2.png", "st3": "m0/th/lesson/img/st2.webp",
              "st5": "m0/th/lesson/img/st5.webp"}
RINGS_MOPI = {
    "me": "In Mopi’s case, he notices that a phone rule only for the kids feels unfair, and he says so.",
    "people": "In Mopi’s case, his father asks for phones away, then checks his own; his sister laughs along.",
    "places": "In Mopi’s case, the dinner table is where the family is meant to talk, and where the phones come out.",
    "platforms": "In Mopi’s case, his father’s work chats keep buzzing late into the night, even at dinner.",
    "rules": "In Mopi’s case, the family’s phones-away rule applies to the kids, but not to their father.",
}
MARK_CARDS = [
    ("Phones put away to talk at dinner", "star"), ("Dad can work from home on his phone", "star"), ("A family rule about phones at meals", "star"),
    ("Work chats buzzing late at night", "bang"), ("Dad checks his phone at dinner", "bang"), ("A phone rule only the kids follow", "bang"),
]
PLAN_MOPI_PH = "e.g. Ask Dad for a phones-away dinner for everyone"

POST_STORY = [
    "Mopi, 14, lives in [Singapore] and posts short comedy skits on his story. His friends quote his jokes at school.",
    "For fun, he shares an anonymous question link. The first questions are friendly. Then: “Why is your voice so weird?” “Nobody thinks you’re funny.”",
    "He keeps refreshing to see what comes next. He stops posting skits and goes quiet at lunch, wondering which friend sent them.",
    "His sister asks why he stopped making videos. “Got bored,” Mopi says.",
]
POST_ALT = [
    "Mopi laughs at his laptop, recording a skit. Cards show: New skit on my story, and his friends Ethan and Arif replying with laughs.",
    "Close-up of Mopi looking shocked at his phone. Cards show anonymous questions: Why is your voice so weird? Nobody thinks you’re funny.",
    "Mopi stands with his phone, hand on his chin, worried. Cards say: Refreshing, and lunch: quiet. He wonders: Which friend sent them?",
    "Mopi sits on the sofa with his phone. His sister asks: Why did you stop making videos? Mopi says: Got bored.",
]
POST_IMG = {"s1": "post_s1.png", "s2": "m0/id/posttest/img/s2.webp", "s3": "post_s3.png", "s4": "post_s4.png"}
POST_K = {
    "question": "What best explains what’s happening to Mopi?",
    "options": [
        "They’re just anonymous messages, so Mopi should ignore them and move on.",
        "Posting is the real problem, so Mopi should stop sharing online for good.",
        "Friends help, but the anonymous insults hurt and hiding them is worse.",
    ],
    "feedback": [
        ("Not quite", "Anonymous words can still hurt.",
         "Mopi has stopped making skits and pulls away from his friends at lunch. The messages are affecting his real life."),
        ("Almost", "Look again: is posting the whole story?",
         "You spotted what’s hurting Mopi. But making skits is how he shares his humour with friends. The problem is the person sending the insults, not Mopi."),
        ("That’s right!", "You saw how the pieces fit together.",
         "Good thinking. His friends support Mopi, while the anonymous insults hurt him, and hiding it leaves him alone with them. Seeing this clearly is the first step to digital thriving."),
    ],
}

PRE_OV = r'''[
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "🎺", msg: "CCA band", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { icon: "🟢", msg: "Close friends story", bg: "#ECFAF7" },
                                      { av: "av_fah", who: "Jia Hui", msg: "Love your voice! 🎶" }]),
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "📵", msg: "Phones off during school hours", bg: "#F4F4F4" },
                                      { icon: "💬", who: "Class chat", msg: "Screenshot: Tilo singing 😂😂", big: 1, bg: "#FFEBEE", fg: "#C62828" }]),
    ov => IDC(ov, 1240, 60, 620, .3, [{ icon: "😂", msg: "😂 😂 😂 all evening", bg: "#F4F4F4" }, { icon: "🎺", msg: "Band practice: skipped", bg: "#FFEBEE", fg: "#C62828" },
                                      { icon: "🚪", msg: "Tilo left the class chat", bg: "#F4F4F4" }])
  ]'''
LESSON_OV = r'''[
    ov => { ov.appendChild(D(txt("div", "tagname", "left:430px;top:60px", "📍 Singapore"), .1));
            IDC(ov, 1260, 60, 600, .4, [{ icon: "🕚", msg: "11:30 pm", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { icon: "💼", who: "Dad", msg: "Work chat: 23 new messages", bg: "#F4F4F4" }]); },
    ov => IDC(ov, 1260, 60, 600, .2, [{ icon: "👨", who: "Dad", msg: "Phones away at dinner, please.", bg: "#F0E5F4" },
                                      { icon: "📳", msg: "Dad’s phone buzzes. He checks it.", big: 1, bg: "#FFEBEE", fg: "#C62828" }]),
    ov => { IDC(ov, 1260, 60, 600, .3, [{ av: "head_mopi", who: "Mopi", msg: "Why should we? You’re always on yours.", bg: "#E3F7FD" }]);
            IDC(ov, 1260, 330, 600, 1.6, [{ icon: "😆", who: "Sister", msg: "Haha!", bg: "#F4F4F4" }, { icon: "👨", who: "Dad", msg: "…", bg: "#F0E5F4" }]); },
    () => {},
    () => {}
  ]'''
POST_OV = r'''[
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "🎬", msg: "New skit on my story", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { av: "av_shone", who: "Ethan", msg: "😂 Say it again tomorrow!" },
                                      { av: "av_bank2", who: "Arif", msg: "Best one yet!" }]),
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "❓", msg: "Ask me anything · anonymous", big: 1, bg: "#F0E5F4", fg: "var(--P)" },
                                      { icon: "👤", msg: "Why is your voice so weird?", bg: "#FFEBEE", fg: "#C62828" }, { icon: "👤", msg: "Nobody thinks you’re funny.", bg: "#FFEBEE", fg: "#C62828" }]),
    ov => { IDC(ov, 1240, 60, 620, .3, [{ icon: "🔄", msg: "Refreshing…", bg: "#F4F4F4" }, { icon: "🍱", msg: "Lunch: quiet", bg: "#F0E5F4" }]);
            IDT(ov, 1180, 330, 700, 1.6, "“Which friend sent them?”"); },
    ov => { IDC(ov, 1240, 60, 620, .3, [{ icon: "👧", who: "Sister", msg: "Why did you stop making videos?", bg: "#F0E5F4" }]);
            IDC(ov, 1240, 290, 620, 1.6, [{ av: "mopi", who: "Mopi", msg: "Got bored.", bg: "#E3F7FD" }]); }
  ]'''

COUNTRY = "Singapore"
COUNTRY_L = {"ms": "Singapura", "zh": "新加坡"}

# Bahasa Melayu (sentence level, so the voice-over can reuse them). Native review needed.
MS = {
    "Tilo, 14, is in Secondary 2 in [Singapore] and plays in her school’s [CCA band].": "Tilo, 14 tahun, berada di Menengah 2 di [Singapura] dan bermain dalam [kumpulan pancaragam KKK] sekolahnya.",
    "She posts everyday moments to a close-friends story only her group can see.": "Dia menyiarkan detik-detik hariannya dalam cerita kawan rapat yang hanya boleh dilihat oleh kumpulannya.",
    "Phones stay off during school hours now.": "Kini telefon mesti dimatikan sepanjang waktu sekolah.",
    "When she switches hers on after school, someone has screenshotted her video of herself singing and posted it in the class chat.": "Apabila dia menghidupkan telefonnya selepas sekolah, seseorang telah mengambil tangkapan skrin videonya menyanyi dan menyiarkannya dalam sembang kelas.",
    "Laughing emojis keep coming all evening.": "Emoji ketawa terus masuk sepanjang petang.",
    "The next day she skips band practice, leaves the class chat, and tells no one why.": "Keesokan harinya dia ponteng latihan pancaragam, keluar daripada sembang kelas, dan tidak memberitahu sesiapa sebabnya.",
    "Tilo sits on her bed with her phone.": "Tilo duduk di atas katil dengan telefonnya.",
    "Cards show: CCA band, her close-friends story, and her friend Jia Hui replying: Love your voice!": "Kad menunjukkan: pancaragam KKK, cerita kawan rapatnya, dan kawannya Jia Hui membalas: Suka suara kau!",
    "Close-up of Tilo looking shocked at her phone.": "Gambar dekat Tilo memandang telefonnya dengan terkejut.",
    "Cards say: Phones off during school hours, and the class chat with a screenshot of her singing video and laughing emojis.": "Kad menyatakan: Telefon dimatikan semasa waktu sekolah, dan sembang kelas dengan tangkapan skrin video nyanyiannya serta emoji ketawa.",
    "Tilo sits on her bed in a dark room at night.": "Tilo duduk di atas katil di dalam bilik yang gelap pada waktu malam.",
    "Cards say: laughing emojis all evening, band practice skipped, and Tilo left the class chat.": "Kad menyatakan: emoji ketawa sepanjang petang, latihan pancaragam diponteng, dan Tilo keluar daripada sembang kelas.",
    "What best explains what’s happening to Tilo?": "Apakah yang paling tepat menerangkan apa yang berlaku kepada Tilo?",
    "It was only a silly video, so Tilo should laugh along and move on.": "Itu cuma video lucu, jadi Tilo patut ketawa bersama dan lupakan saja.",
    "Posting is the real problem, so Tilo should stop sharing anything.": "Menyiarkan ialah masalah sebenar, jadi Tilo patut berhenti berkongsi apa-apa.",
    "Band helps, but the screenshot hurts and hiding it makes it worse.": "Pancaragam membantu, tetapi tangkapan skrin itu menyakitkan dan merahsiakannya memburukkan keadaan.",
    "A ‘silly’ post can still hurt.": "Siaran yang ‘lucu’ masih boleh menyakitkan.",
    "Tilo has left the class chat and skipped band practice.": "Tilo telah keluar daripada sembang kelas dan ponteng latihan pancaragam.",
    "What happened online is affecting her real life.": "Apa yang berlaku dalam talian menjejaskan kehidupan sebenarnya.",
    "Look again: is posting the whole story?": "Lihat semula: adakah menyiarkan itu keseluruhan ceritanya?",
    "You spotted what’s hurting Tilo.": "Kamu nampak apa yang menyakiti Tilo.",
    "But sharing with her close friends is how she connects.": "Tetapi berkongsi dengan kawan rapatnya ialah cara dia berhubung.",
    "The problem is the person who screenshotted it, not Tilo.": "Masalahnya ialah orang yang mengambil tangkapan skrin itu, bukan Tilo.",
    "Her band friends support Tilo, while the screenshot hurts her, and telling no one means facing it alone.": "Kawan-kawan pancaragamnya menyokong Tilo, manakala tangkapan skrin itu menyakitinya, dan tidak memberitahu sesiapa bermakna menghadapinya seorang diri.",
    "Mopi, 13, lives in [Singapore] with his father and older sister.": "Mopi, 13 tahun, tinggal di [Singapura] bersama bapa dan kakaknya.",
    "His father works long hours and is on work chats late into the night.": "Bapanya bekerja berjam-jam lamanya dan sibuk dengan sembang kerja hingga lewat malam.",
    "At dinner his father tells the kids to put their phones away.": "Semasa makan malam, bapanya menyuruh anak-anak menyimpan telefon mereka.",
    "Then his own phone buzzes, and he checks it.": "Kemudian telefonnya sendiri bergetar, dan dia memeriksanya.",
    "“Why should we?": "“Kenapa kami perlu simpan?",
    "You’re always on yours,” Mopi says.": "Ayah sendiri asyik dengan telefon,” kata Mopi.",
    "His sister laughs.": "Kakaknya ketawa.",
    "His father goes quiet.": "Bapanya terdiam.",
    "At night, Mopi sits on the sofa with his phone while his father stands behind him.": "Pada waktu malam, Mopi duduk di sofa dengan telefonnya sementara bapanya berdiri di belakangnya.",
    "Cards show: 📍 Singapore, 11:30 pm, and Dad’s work chat with 23 new messages.": "Kad menunjukkan: 📍 Singapura, 11.30 malam, dan sembang kerja Ayah dengan 23 mesej baharu.",
    "Mopi sits at the kitchen table with his phone.": "Mopi duduk di meja dapur dengan telefonnya.",
    "Cards say: Dad: Phones away at dinner, please.": "Kad menyatakan: Ayah: Simpan telefon semasa makan malam, ya.",
    "Then Dad’s phone buzzes, and he checks it.": "Kemudian telefon Ayah bergetar, dan dia memeriksanya.",
    "Close-up of Mopi in the kitchen, looking unimpressed.": "Gambar dekat Mopi di dapur, kelihatan tidak berpuas hati.",
    "Mopi says: Why should we?": "Mopi berkata: Kenapa kami perlu simpan?",
    "You’re always on yours.": "Ayah sendiri asyik dengan telefon.",
    "Dad says nothing.": "Ayah tidak berkata apa-apa.",
    "In Mopi’s case, he notices that a phone rule only for the kids feels unfair, and he says so.": "Bagi Mopi, dia rasa peraturan telefon yang hanya untuk anak-anak tidak adil, dan dia menyuarakannya.",
    "In Mopi’s case, his father asks for phones away, then checks his own; his sister laughs along.": "Bagi Mopi, bapanya menyuruh mereka menyimpan telefon, kemudian memeriksa telefonnya sendiri; kakaknya turut ketawa.",
    "In Mopi’s case, the dinner table is where the family is meant to talk, and where the phones come out.": "Bagi Mopi, meja makan sepatutnya tempat keluarga berbual, tetapi di situlah telefon dikeluarkan.",
    "In Mopi’s case, his father’s work chats keep buzzing late into the night, even at dinner.": "Bagi Mopi, sembang kerja bapanya terus bergetar hingga lewat malam, malah semasa makan malam.",
    "In Mopi’s case, the family’s phones-away rule applies to the kids, but not to their father.": "Bagi Mopi, peraturan simpan telefon dalam keluarga itu terpakai kepada anak-anak, tetapi bukan kepada bapa mereka.",
    "Phones put away to talk at dinner": "Telefon disimpan untuk berbual semasa makan malam",
    "Dad can work from home on his phone": "Ayah boleh bekerja dari rumah dengan telefonnya",
    "A family rule about phones at meals": "Peraturan keluarga tentang telefon semasa makan",
    "Work chats buzzing late at night": "Sembang kerja bergetar hingga lewat malam",
    "Dad checks his phone at dinner": "Ayah memeriksa telefonnya semasa makan malam",
    "A phone rule only the kids follow": "Peraturan telefon yang hanya diikuti anak-anak",
    "e.g. Ask Dad for a phones-away dinner for everyone": "cth. Minta Ayah buat makan malam tanpa telefon untuk semua orang",
    "Mopi, 14, lives in [Singapore] and posts short comedy skits on his story.": "Mopi, 14 tahun, tinggal di [Singapura] dan menyiarkan sketsa lawak pendek dalam ceritanya.",
    "His friends quote his jokes at school.": "Kawan-kawannya mengulang lawaknya di sekolah.",
    "For fun, he shares an anonymous question link.": "Untuk suka-suka, dia berkongsi pautan soalan tanpa nama.",
    "The first questions are friendly.": "Soalan-soalan pertama mesra.",
    "Then: “Why is your voice so weird?”": "Kemudian: “Kenapa suara kau pelik sangat?”",
    "“Nobody thinks you’re funny.”": "“Tak ada orang rasa kau kelakar.”",
    "He keeps refreshing to see what comes next.": "Dia terus menyegar semula untuk melihat apa yang datang seterusnya.",
    "He stops posting skits and goes quiet at lunch, wondering which friend sent them.": "Dia berhenti menyiarkan sketsa dan diam semasa makan tengah hari, tertanya-tanya kawan mana yang menghantarnya.",
    "His sister asks why he stopped making videos.": "Kakaknya bertanya mengapa dia berhenti membuat video.",
    "“Got bored,” Mopi says.": "“Dah bosan,” kata Mopi.",
    "Mopi laughs at his laptop, recording a skit.": "Mopi ketawa di depan komputer ribanya, merakam sketsa.",
    "Cards show: New skit on my story, and his friends Ethan and Arif replying with laughs.": "Kad menunjukkan: Sketsa baharu dalam ceritaku, dan kawan-kawannya Ethan dan Arif membalas dengan ketawa.",
    "Close-up of Mopi looking shocked at his phone.": "Gambar dekat Mopi memandang telefonnya dengan terkejut.",
    "Cards show anonymous questions: Why is your voice so weird?": "Kad menunjukkan soalan tanpa nama: Kenapa suara kau pelik sangat?",
    "Nobody thinks you’re funny.": "Tak ada orang rasa kau kelakar.",
    "Mopi stands with his phone, hand on his chin, worried.": "Mopi berdiri dengan telefonnya, tangan di dagu, risau.",
    "Cards say: Refreshing, and lunch: quiet.": "Kad menyatakan: Menyegar semula, dan makan tengah hari: diam.",
    "He wonders: Which friend sent them?": "Dia tertanya-tanya: Kawan mana yang hantar?",
    "Mopi sits on the sofa with his phone.": "Mopi duduk di sofa dengan telefonnya.",
    "His sister asks: Why did you stop making videos?": "Kakaknya bertanya: Kenapa kau berhenti buat video?",
    "Mopi says: Got bored.": "Mopi berkata: Dah bosan.",
    "What best explains what’s happening to Mopi?": "Apakah yang paling tepat menerangkan apa yang berlaku kepada Mopi?",
    "They’re just anonymous messages, so Mopi should ignore them and move on.": "Itu cuma mesej tanpa nama, jadi Mopi patut abaikannya dan teruskan hidup.",
    "Posting is the real problem, so Mopi should stop sharing online for good.": "Menyiarkan ialah masalah sebenar, jadi Mopi patut berhenti berkongsi dalam talian terus.",
    "Friends help, but the anonymous insults hurt and hiding them is worse.": "Kawan membantu, tetapi hinaan tanpa nama itu menyakitkan dan merahsiakannya lebih teruk.",
    "Anonymous words can still hurt.": "Kata-kata tanpa nama masih boleh menyakitkan.",
    "Mopi has stopped making skits and pulls away from his friends at lunch.": "Mopi telah berhenti membuat sketsa dan menjauhkan diri daripada kawan-kawannya semasa makan tengah hari.",
    "The messages are affecting his real life.": "Mesej-mesej itu menjejaskan kehidupan sebenarnya.",
    "You spotted what’s hurting Mopi.": "Kamu nampak apa yang menyakiti Mopi.",
    "But making skits is how he shares his humour with friends.": "Tetapi membuat sketsa ialah cara dia berkongsi jenakanya dengan kawan-kawan.",
    "The problem is the person sending the insults, not Mopi.": "Masalahnya ialah orang yang menghantar hinaan itu, bukan Mopi.",
    "His friends support Mopi, while the anonymous insults hurt him, and hiding it leaves him alone with them.": "Kawan-kawannya menyokong Mopi, manakala hinaan tanpa nama itu menyakitinya, dan merahsiakannya membiarkan dia seorang diri menghadapinya.",
    "📍 Singapore": "📍 Singapura", "CCA band": "Pancaragam KKK", "Close friends story": "Cerita kawan rapat", "Jia Hui": "Jia Hui",
    "Love your voice! 🎶": "Suka suara kau! 🎶", "Phones off during school hours": "Telefon dimatikan semasa waktu sekolah", "Class chat": "Sembang kelas",
    "Screenshot: Tilo singing 😂😂": "Tangkapan skrin: Tilo menyanyi 😂😂", "😂 😂 😂 all evening": "😂 😂 😂 sepanjang petang",
    "Band practice: skipped": "Latihan pancaragam: ponteng", "Tilo left the class chat": "Tilo keluar daripada sembang kelas",
    "11:30 pm": "11.30 malam", "Work chat: 23 new messages": "Sembang kerja: 23 mesej baharu", "Phones away at dinner, please.": "Simpan telefon semasa makan malam, ya.",
    "Dad’s phone buzzes. He checks it.": "Telefon Ayah bergetar. Dia memeriksanya.", "Why should we? You’re always on yours.": "Kenapa kami perlu simpan? Ayah sendiri asyik dengan telefon.",
    "Sister": "Kakak", "Haha!": "Haha!", "…": "…", "New skit on my story": "Sketsa baharu dalam ceritaku", "Ethan": "Ethan", "😂 Say it again tomorrow!": "😂 Cakap lagi esok!",
    "Arif": "Arif", "Best one yet!": "Yang paling best setakat ini!", "Ask me anything · anonymous": "Tanya apa saja · tanpa nama",
    "Why is your voice so weird?": "Kenapa suara kau pelik sangat?", "Refreshing…": "Menyegar semula…", "Lunch: quiet": "Makan tengah hari: diam",
    "“Which friend sent them?”": "“Kawan mana yang hantar?”", "Why did you stop making videos?": "Kenapa kau berhenti buat video?", "Got bored.": "Dah bosan.",
}

# Simplified Chinese (华文), sentence level. Native review needed.
ZH = {
    "Tilo, 14, is in Secondary 2 in [Singapore] and plays in her school’s [CCA band].": "Tilo 今年 14 岁，在[新加坡]读中二，参加学校的[课外活动乐队]。",
    "She posts everyday moments to a close-friends story only her group can see.": "她把日常点滴发到只有好友圈才看得到的“密友”限时动态。",
    "Phones stay off during school hours now.": "现在上课时间手机必须关机。",
    "When she switches hers on after school, someone has screenshotted her video of herself singing and posted it in the class chat.": "放学后她一开机，就发现有人截下了她唱歌的视频，发到了班级群里。",
    "Laughing emojis keep coming all evening.": "整个晚上，大笑的表情不断涌进来。",
    "The next day she skips band practice, leaves the class chat, and tells no one why.": "第二天，她没去乐队练习，退出了班级群，也没告诉任何人原因。",
    "Tilo sits on her bed with her phone.": "Tilo 拿着手机坐在床上。",
    "Cards show: CCA band, her close-friends story, and her friend Jia Hui replying: Love your voice!": "卡片显示：课外活动乐队、她的密友动态，以及朋友 Jia Hui 回复：好喜欢你的声音！",
    "Close-up of Tilo looking shocked at her phone.": "Tilo 震惊地看着手机的特写。",
    "Cards say: Phones off during school hours, and the class chat with a screenshot of her singing video and laughing emojis.": "卡片写着：上课时间手机关机，以及班级群里她唱歌视频的截图和大笑表情。",
    "Tilo sits on her bed in a dark room at night.": "晚上，Tilo 坐在黑暗房间里的床上。",
    "Cards say: laughing emojis all evening, band practice skipped, and Tilo left the class chat.": "卡片写着：整晚的大笑表情、没去乐队练习，以及 Tilo 退出了班级群。",
    "What best explains what’s happening to Tilo?": "哪一个最能解释 Tilo 发生了什么事？",
    "It was only a silly video, so Tilo should laugh along and move on.": "那只是个好笑的视频，所以 Tilo 应该一起笑笑，然后放下。",
    "Posting is the real problem, so Tilo should stop sharing anything.": "发帖才是真正的问题，所以 Tilo 应该什么都不再分享。",
    "Band helps, but the screenshot hurts and hiding it makes it worse.": "乐队给她支持，但截图伤害了她，而瞒着不说让情况更糟。",
    "A ‘silly’ post can still hurt.": "“好笑”的帖子也可能伤人。",
    "Tilo has left the class chat and skipped band practice.": "Tilo 已经退出班级群，也没去乐队练习。",
    "What happened online is affecting her real life.": "网上发生的事正在影响她的真实生活。",
    "Look again: is posting the whole story?": "再看看：发帖就是全部原因吗？",
    "You spotted what’s hurting Tilo.": "你看出了是什么在伤害 Tilo。",
    "But sharing with her close friends is how she connects.": "可是和好友分享，是她和别人保持联系的方式。",
    "The problem is the person who screenshotted it, not Tilo.": "问题在于截图的那个人，而不是 Tilo。",
    "Her band friends support Tilo, while the screenshot hurts her, and telling no one means facing it alone.": "乐队的朋友支持着 Tilo，而截图伤害了她，不告诉任何人就意味着要独自面对。",
    "Mopi, 13, lives in [Singapore] with his father and older sister.": "Mopi 今年 13 岁，和爸爸、姐姐住在[新加坡]。",
    "His father works long hours and is on work chats late into the night.": "他的爸爸工作时间很长，常常到深夜还在回工作群的信息。",
    "At dinner his father tells the kids to put their phones away.": "吃晚饭时，爸爸叫孩子们把手机收起来。",
    "Then his own phone buzzes, and he checks it.": "接着他自己的手机震动，他就拿起来看。",
    "“Why should we?": "“为什么我们要收？",
    "You’re always on yours,” Mopi says.": "你自己总是在用手机。”Mopi 说。",
    "His sister laughs.": "姐姐笑了出来。",
    "His father goes quiet.": "爸爸沉默了。",
    "At night, Mopi sits on the sofa with his phone while his father stands behind him.": "晚上，Mopi 拿着手机坐在沙发上，爸爸站在他身后。",
    "Cards show: 📍 Singapore, 11:30 pm, and Dad’s work chat with 23 new messages.": "卡片显示：📍 新加坡、晚上 11:30，以及爸爸的工作群有 23 条新信息。",
    "Mopi sits at the kitchen table with his phone.": "Mopi 拿着手机坐在厨房的餐桌旁。",
    "Cards say: Dad: Phones away at dinner, please.": "卡片写着：爸爸：吃饭时请把手机收起来。",
    "Then Dad’s phone buzzes, and he checks it.": "接着爸爸的手机震动，他就拿起来看。",
    "Close-up of Mopi in the kitchen, looking unimpressed.": "Mopi 在厨房里一脸不以为然的特写。",
    "Mopi says: Why should we?": "Mopi 说：为什么我们要收？",
    "You’re always on yours.": "你自己总是在用手机。",
    "Dad says nothing.": "爸爸什么也没说。",
    "In Mopi’s case, he notices that a phone rule only for the kids feels unfair, and he says so.": "以 Mopi 来说，他觉得只管孩子的手机规定不公平，而且说了出来。",
    "In Mopi’s case, his father asks for phones away, then checks his own; his sister laughs along.": "以 Mopi 来说，爸爸叫大家收起手机，自己却看手机；姐姐也跟着笑。",
    "In Mopi’s case, the dinner table is where the family is meant to talk, and where the phones come out.": "以 Mopi 来说，餐桌本该是一家人聊天的地方，却也是手机拿出来的地方。",
    "In Mopi’s case, his father’s work chats keep buzzing late into the night, even at dinner.": "以 Mopi 来说，爸爸的工作群一直震到深夜，连吃饭时也不停。",
    "In Mopi’s case, the family’s phones-away rule applies to the kids, but not to their father.": "以 Mopi 来说，家里收起手机的规定只管孩子，不管爸爸。",
    "Phones put away to talk at dinner": "吃饭时收起手机来聊天", "Dad can work from home on his phone": "爸爸可以用手机在家工作",
    "A family rule about phones at meals": "关于吃饭时用手机的家规", "Work chats buzzing late at night": "工作群深夜还在震动",
    "Dad checks his phone at dinner": "爸爸吃饭时看手机", "A phone rule only the kids follow": "只有孩子遵守的手机规定",
    "e.g. Ask Dad for a phones-away dinner for everyone": "例如：请爸爸让全家吃饭时都不用手机",
    "Mopi, 14, lives in [Singapore] and posts short comedy skits on his story.": "Mopi 今年 14 岁，住在[新加坡]，常在限时动态发搞笑短剧。",
    "His friends quote his jokes at school.": "朋友们在学校会模仿他的笑话。",
    "For fun, he shares an anonymous question link.": "为了好玩，他分享了一个匿名提问链接。",
    "The first questions are friendly.": "最先收到的问题都很友善。",
    "Then: “Why is your voice so weird?”": "接着：“你的声音怎么这么怪？”",
    "“Nobody thinks you’re funny.”": "“根本没人觉得你好笑。”",
    "He keeps refreshing to see what comes next.": "他不停刷新，想看看接下来还会有什么。",
    "He stops posting skits and goes quiet at lunch, wondering which friend sent them.": "他不再发短剧，午餐时也变得沉默，心里一直猜是哪个朋友发的。",
    "His sister asks why he stopped making videos.": "姐姐问他为什么不再拍视频了。",
    "“Got bored,” Mopi says.": "“腻了。”Mopi 说。",
    "Mopi laughs at his laptop, recording a skit.": "Mopi 对着笔记本电脑大笑，正在录短剧。",
    "Cards show: New skit on my story, and his friends Ethan and Arif replying with laughs.": "卡片显示：我的动态有新短剧，朋友 Ethan 和 Arif 笑着回复。",
    "Close-up of Mopi looking shocked at his phone.": "Mopi 震惊地看着手机的特写。",
    "Cards show anonymous questions: Why is your voice so weird?": "卡片显示匿名问题：你的声音怎么这么怪？",
    "Nobody thinks you’re funny.": "根本没人觉得你好笑。",
    "Mopi stands with his phone, hand on his chin, worried.": "Mopi 拿着手机站着，手托下巴，一脸担心。",
    "Cards say: Refreshing, and lunch: quiet.": "卡片写着：刷新中，以及午餐：沉默。",
    "He wonders: Which friend sent them?": "他心想：是哪个朋友发的？",
    "Mopi sits on the sofa with his phone.": "Mopi 拿着手机坐在沙发上。",
    "His sister asks: Why did you stop making videos?": "姐姐问：你为什么不拍视频了？",
    "Mopi says: Got bored.": "Mopi 说：腻了。",
    "What best explains what’s happening to Mopi?": "哪一个最能解释 Mopi 发生了什么事？",
    "They’re just anonymous messages, so Mopi should ignore them and move on.": "那只是匿名信息，所以 Mopi 应该别理会，继续过日子。",
    "Posting is the real problem, so Mopi should stop sharing online for good.": "发帖才是真正的问题，所以 Mopi 应该从此不再在网上分享。",
    "Friends help, but the anonymous insults hurt and hiding them is worse.": "朋友给他支持，但匿名辱骂伤害了他，而瞒着不说更糟。",
    "Anonymous words can still hurt.": "匿名的话也可能伤人。",
    "Mopi has stopped making skits and pulls away from his friends at lunch.": "Mopi 已经不再拍短剧，午餐时也疏远了朋友。",
    "The messages are affecting his real life.": "这些信息正在影响他的真实生活。",
    "You spotted what’s hurting Mopi.": "你看出了是什么在伤害 Mopi。",
    "But making skits is how he shares his humour with friends.": "可是拍短剧是他和朋友分享幽默的方式。",
    "The problem is the person sending the insults, not Mopi.": "问题在于发辱骂信息的人，而不是 Mopi。",
    "His friends support Mopi, while the anonymous insults hurt him, and hiding it leaves him alone with them.": "朋友们支持着 Mopi，而匿名辱骂伤害了他，瞒着不说让他只能独自承受。",
    "Not quite": "不太对", "Almost": "差一点", "That’s right!": "答对了！", "You saw how the pieces fit together.": "你看出了各部分是怎样联系起来的。",
    "Good thinking.": "想得好。", "Seeing this clearly is the first step to digital thriving.": "看清这一点，是迈向数码健康成长的第一步。",
    "📍 Singapore": "📍 新加坡", "CCA band": "课外活动乐队", "Close friends story": "密友动态", "Jia Hui": "Jia Hui", "Love your voice! 🎶": "好喜欢你的声音！🎶",
    "Phones off during school hours": "上课时间手机关机", "Class chat": "班级群", "Screenshot: Tilo singing 😂😂": "截图：Tilo 唱歌 😂😂",
    "😂 😂 😂 all evening": "😂 😂 😂 整个晚上", "Band practice: skipped": "乐队练习：没去", "Tilo left the class chat": "Tilo 退出了班级群",
    "11:30 pm": "晚上 11:30", "Work chat: 23 new messages": "工作群：23 条新信息", "Phones away at dinner, please.": "吃饭时请把手机收起来。",
    "Dad’s phone buzzes. He checks it.": "爸爸的手机震动。他拿起来看。", "Why should we? You’re always on yours.": "为什么我们要收？你自己总是在用手机。",
    "Sister": "姐姐", "Dad": "爸爸", "Haha!": "哈哈！", "…": "…", "New skit on my story": "我的动态有新短剧", "Ethan": "Ethan", "😂 Say it again tomorrow!": "😂 明天再说一次！",
    "Arif": "Arif", "Best one yet!": "目前最好笑的一个！", "Ask me anything · anonymous": "随便问我 · 匿名", "Why is your voice so weird?": "你的声音怎么这么怪？",
    "Refreshing…": "刷新中…", "Lunch: quiet": "午餐：沉默", "“Which friend sent them?”": "“是哪个朋友发的？”",
    "Why did you stop making videos?": "你为什么不拍视频了？", "Got bored.": "腻了。",
}
LOCAL = {"ms": MS, "zh": ZH}
# English voice-over: quoted speech performed by a character voice (Kokoro voice, speed)
VO_QUOTES = {"posttest": {"story4": ["am_puck", 0.98]}}
# Two second languages: each has its own build (m0/sg/ms, m0/sg/zh); the language menus link to the other one.
SIBLINGS = {"ms": ("Bahasa Melayu", "../ms/"), "zh": ("华文", "../zh/")}


# revision 1 (ID draft from the agreed story; needs review by the ID lead and the country team)
WEB_NOTES = {
    "school": "At 13, Mopi still lives by the phone rules the adults around him set.",
    "people": "His father works long hours, and his sister laughs along when Mopi speaks up.",
    "rules": "The family’s phones-away rule applies to the kids, but not to their father.",
    "phone": "His father’s work chats keep buzzing late into the night, even at dinner.",
    "home": "The dinner table is where the family is meant to talk, and where the phones come out."
}
VALS_THOUGHTS = ["“I like it when we talk at dinner.”", "“I feel annoyed when rules aren’t fair.”"]
LOCAL.setdefault('ms', {}).update({
    "At 13, Mopi still lives by the phone rules the adults around him set.": "Pada usia 13 tahun, Mopi masih mengikut peraturan telefon yang ditetapkan oleh orang dewasa di sekelilingnya.",
    "His father works long hours, and his sister laughs along when Mopi speaks up.": "Ayahnya bekerja berjam-jam lamanya, dan kakaknya ikut ketawa apabila Mopi bersuara.",
    "The family’s phones-away rule applies to the kids, but not to their father.": "Peraturan simpan telefon keluarga itu terpakai untuk anak-anak, tetapi tidak untuk ayah mereka.",
    "His father’s work chats keep buzzing late into the night, even at dinner.": "Sembang kerja ayahnya terus berbunyi hingga lewat malam, malah semasa makan malam.",
    "The dinner table is where the family is meant to talk, and where the phones come out.": "Meja makan malam sepatutnya tempat keluarga berbual, tetapi di situlah telefon dikeluarkan.",
    "“I like it when we talk at dinner.”": "“Aku suka bila kami berbual semasa makan malam.”",
    "“I feel annoyed when rules aren’t fair.”": "“Aku rasa geram bila peraturan tidak adil.”"
})
LOCAL.setdefault('zh', {}).update({
    "At 13, Mopi still lives by the phone rules the adults around him set.": "Mopi 才 13 岁，还得遵守身边大人定下的手机规矩。",
    "His father works long hours, and his sister laughs along when Mopi speaks up.": "他的爸爸工作时间很长，Mopi 开口说话时，姐姐也跟着笑。",
    "The family’s phones-away rule applies to the kids, but not to their father.": "家里“收起手机”的规矩只管孩子，不管爸爸。",
    "His father’s work chats keep buzzing late into the night, even at dinner.": "爸爸的工作群聊到深夜还在响，连吃晚饭时也一样。",
    "The dinner table is where the family is meant to talk, and where the phones come out.": "饭桌本来是一家人聊天的地方，手机却总在那里拿出来。",
    "“I like it when we talk at dinner.”": "“我喜欢我们在晚饭时聊天。”",
    "“I feel annoyed when rules aren’t fair.”": "“规矩不公平时，我会觉得很烦。”"
})
