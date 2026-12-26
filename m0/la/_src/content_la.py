"""Lao PDR (m0/la) content: stories, knowledge question, feedback and the lesson activities built on the story.
Source: agreed contextualized story table (Lao PDR row). Story, question and feedback text are verbatim from the table.
Lesson activity wording (rings notes, mark cards, plan example), the overlay cards and the names Vone and Kham are an ID
adaptation of the Lao story; they need review by the ID lead and the Lao country team.
Pictures: studio cut-outs on existing course scenes and studio renders (scenes.py). No temple or classroom render exists: pre s1 shows
the village terraces (the card names the temple wall), lesson st2 uses the school library as the ICT class. The grandfather (lesson st4)
and the uncle (post s4) reuse the adult figures of existing scenes. Lao translations by Claude; native review needed. Text uses a
bundled subset of Noto Sans Lao."""

PRE_STORY = [
    "Tilo, 14, lives with her aunt in a village in [Oudomxay]. The only good signal is by [the temple wall], where she joins an online study group with students from [Vientiane].",
    "The group helps her with maths. But when she shares a photo of her homework, two city students joke about her “village handwriting” and her old phone.",
    "Tilo stops sending answers and starts skipping the evening sessions. She spends that time alone, worried she’s not good enough for the group.",
    "Her aunt asks why she no longer goes to [the temple wall]. “The signal is bad,” Tilo says. She doesn’t want to admit the jokes made her feel small.",
]
PRE_ALT = [
    "Tilo stands by a village porch above rice terraces, looking at her phone. Cards show: 📍 Oudomxay, Lao PDR, signal by the temple wall, and the online study group with students from Vientiane.",
    "Tilo looks down at her phone, unhappy. Cards show the study group chat: a photo of her homework, and jokes about her village handwriting and her old phone.",
    "Tilo sits at a laptop in a dark room, thinking. Cards say: evening session skipped, and answers not sent.",
    "Tilo and her aunt in the kitchen. Her aunt asks: Why don’t you go to the temple wall anymore? Tilo says: The signal is bad.",
]
PRE_IMG = {"s1": "pre_s1.png", "s2": "pre_s2.png", "s3": "pre_s3.png", "s4": "m0/id/pretest/img/s4.webp"}
PRE_K = {
    "question": "What best explains what’s happening to Tilo?",
    "options": [
        "They were only joking, so Tilo should stop being so sensitive about it.",
        "The online group is the real problem, so Tilo should leave it for good now.",
        "The group helps her learn, but the jokes hurt and hiding it makes it worse.",
    ],
    "feedback": [
        ("Not quite", "A joke can still hurt.",
         "Tilo has stopped joining a group that helps her learn, and she spends evenings alone. That’s a sign something is wrong, not that she’s too sensitive."),
        ("Almost", "Look again: is the group the whole story?",
         "You spotted that the jokes hurt Tilo. But the group also helps her with maths and connects her with other students. Leaving would take that away, and she’d still have no one to talk to."),
        ("That’s right!", "You saw how the pieces fit together.",
         "Good thinking. The study group supports Tilo, while the jokes and staying quiet are wearing her down. Seeing this clearly is the first step to digital thriving."),
    ],
}

LESSON_STORY = [
    "Mopi, 14, lives in [Vientiane] with his parents and grandfather. He edits short videos for fun and helps his grandfather video-call relatives in [Champasak].",
    "In ICT class, his teacher asks who can’t stop scrolling. Half the class laughs and raises a hand. “It’s our choice how long we use [TikTok],” Mopi says.",
    "That night he plans to watch one video before homework. Autoplay keeps going, and at 1 am he is still scrolling, too tired for morning football.",
    "His grandfather waits at the door with his phone, hoping Mopi will help him call the relatives. “Later,” Mopi says, eyes still on the screen.",
]
LESSON_ALT = [
    "Mopi works on his laptop at his desk. Cards show: 📍 Vientiane, Lao PDR, editing a short video, and Grandpa asking: Can you help me call Champasak?",
    "Mopi speaks up in class next to a classmate. Cards say: Teacher: Who can’t stop scrolling? Half the class raises a hand. Mopi: It’s our choice how long we use TikTok.",
    "Mopi lies on his bed at night scrolling his phone. Cards say: Next video in 3…, 1:00 am, and homework not started.",
    "At night, Mopi sits on the sofa with his phone while his grandfather stands behind him. Grandpa asks: Can we call the relatives now? Mopi says: Later.",
]
LESSON_IMG = {"st1": "lesson_st1.png", "st2": "lesson_st2.png", "st3": "lesson_st3.png", "st4": "m0/br/_src/scenes/lesson_st4.png", "st5": "m0/th/lesson/img/st5.webp"}
RINGS_MOPI = {
    "me": "In Mopi’s case, he enjoys editing videos and says screen time is his choice, but autoplay keeps him up until 1 am.",
    "people": "In Mopi’s case, his grandfather needs his help to call the relatives, and half his class laughs about not being able to stop scrolling.",
    "places": "In Mopi’s case, his phone is with him in bed at night, where one video turns into many.",
    "platforms": "In Mopi’s case, TikTok’s autoplay keeps going long after the one video he planned to watch.",
    "rules": "In Mopi’s case, the ICT class talks about scrolling, but nothing at home decides when the phone goes down.",
}
MARK_CARDS = [
    ("Editing short videos for fun", "star"), ("Video calls with relatives in Champasak", "star"), ("Talking about scrolling in ICT class", "star"),
    ("Autoplay until 1 am", "bang"), ("Too tired for morning football", "bang"), ("Grandpa waiting at the door", "bang"),
]
PLAN_MOPI_PH = "e.g. Help Grandpa call first, then turn off autoplay before homework"

POST_STORY = [
    "Mopi, 15, moved from his village to [Vientiane] to study and lives with his uncle. Every evening, video calls keep him close to his old friends back home.",
    "Lately his old friends post photos from festivals and football games without him. Mopi scrolls through every one, sometimes past midnight.",
    "He starts skipping football practice with his new class. At school he is tired and barely talks to anyone.",
    "His uncle asks if he likes his new school. “It’s fine,” Mopi says. He doesn’t want to sound ungrateful for the chance to study in the city.",
]
POST_ALT = [
    "Mopi smiles at his laptop on a video call. Cards show: 📍 Vientiane, and old friends Vone and Kham waving from home.",
    "Mopi looks at his phone late at night. Cards show his old friends’ posts: a festival and a football game without him, and 12:30 am.",
    "Mopi sits at his desk with his head in his hand. Cards say: football practice skipped, and barely talks at school.",
    "Mopi sits on the sofa while his uncle leans over. His uncle asks: Do you like your new school? Mopi says: It’s fine.",
]
POST_IMG = {"s1": "m0/sg/_src/scenes/post_s1.png", "s2": "post_s2.png", "s3": "m0/ph/_src/scenes/lesson_st3.png", "s4": "m0/th/lesson/img/st4.webp"}
POST_K = {
    "question": "What best explains what’s happening to Mopi?",
    "options": [
        "Missing home is normal, so Mopi just needs some time and nothing else at all.",
        "Video calls are the real problem, so Mopi should stop calling home at night.",
        "Old friends still help, but late scrolling and staying quiet are hurting him.",
    ],
    "feedback": [
        ("Not quite", "Normal doesn’t mean nothing can help.",
         "Missing home is real, but Mopi is losing sleep, skipping football and pulling away from his new class. That’s a sign it’s worth a closer look."),
        ("Almost", "Look again: are the calls the whole story?",
         "You spotted that something is hurting Mopi. But calls with his old friends are a real support. Cutting them would leave him lonelier, and he still wouldn’t be talking to his uncle."),
        ("That’s right!", "You saw how the pieces fit together.",
         "Good thinking. His old friends support Mopi, while late-night scrolling and staying quiet are wearing him down. Seeing this clearly is the first step to digital thriving."),
    ],
}

PRE_OV = r'''[
    ov => { ov.appendChild(D(txt("div", "tagname", "left:430px;top:60px", "📍 Oudomxay, Lao PDR"), .1));
            IDC(ov, 1240, 60, 620, .3, [{ icon: "📶", msg: "Signal by the temple wall", bg: "#ECFAF7" }, { icon: "📚", msg: "Online study group · Vientiane", big: 1, bg: "#F0E5F4", fg: "var(--P)" }]); },
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "📷", msg: "Tilo shared her homework", bg: "#F4F4F4" }, { av: "av_bank", who: "City student", msg: "Village handwriting 😂", bg: "#FFEBEE", fg: "#C62828" },
                                      { av: "av_fah", who: "City student", msg: "Is that phone from 2015?", bg: "#FFEBEE", fg: "#C62828" }]),
    ov => IDC(ov, 1240, 60, 620, .3, [{ icon: "⏸", msg: "Evening session skipped", bg: "#F4F4F4" }, { icon: "✉️", msg: "Answers not sent", bg: "#F0E5F4" }]),
    ov => { IDC(ov, 1240, 60, 620, .3, [{ icon: "👩", who: "Aunt", msg: "Why don’t you go to the temple wall anymore?", bg: "#F0E5F4" }]);
            IDC(ov, 1240, 300, 620, 1.6, [{ av: "av_tilo", who: "Tilo", msg: "The signal is bad.", bg: "#E3F7FD" }]); }
  ]'''
LESSON_OV = r'''[
    ov => { ov.appendChild(D(txt("div", "tagname", "left:430px;top:60px", "📍 Vientiane, Lao PDR"), .1));
            IDC(ov, 1260, 60, 600, .4, [{ icon: "🎬", msg: "Editing a short video", bg: "#ECFAF7" }, { icon: "👴", who: "Grandpa", msg: "Can you help me call Champasak?", bg: "#F0E5F4" }]); },
    ov => IDC(ov, 1260, 60, 600, .2, [{ icon: "👩‍🏫", who: "Teacher", msg: "Who can’t stop scrolling?", bg: "#F0E5F4" }, { icon: "✋", msg: "Half the class raises a hand", bg: "#F4F4F4" },
                                      { av: "head_mopi", who: "Mopi", msg: "It’s our choice how long we use TikTok.", bg: "#E3F7FD" }]),
    ov => IDC(ov, 1260, 60, 600, .3, [{ icon: "▶", msg: "Next video in 3…", bg: "#F4F4F4" }, { icon: "🕐", msg: "1:00 am", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { icon: "📚", msg: "Homework: not started", bg: "#FFEBEE", fg: "#C62828" }]),
    ov => { IDC(ov, 1260, 60, 600, .3, [{ icon: "👴", who: "Grandpa", msg: "Can we call the relatives now?", bg: "#F0E5F4" }]);
            IDC(ov, 1260, 290, 600, 1.6, [{ av: "head_mopi", who: "Mopi", msg: "Later.", bg: "#E3F7FD" }]); },
    () => {}
  ]'''
POST_OV = r'''[
    ov => { ov.appendChild(D(txt("div", "tagname", "left:430px;top:60px", "📍 Vientiane"), .1));
            IDC(ov, 1240, 60, 620, .3, [{ icon: "📹", msg: "Video call · friends back home", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { av: "av_shone", who: "Vone", msg: "Miss you! 👋" },
                                        { av: "av_bank2", who: "Kham", msg: "Come home soon!" }]); },
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "🎉", msg: "Festival photos", bg: "#F4F4F4" }, { icon: "⚽", msg: "Football game · without Mopi", bg: "#F4F4F4" },
                                      { icon: "🕧", msg: "12:30 am", big: 1, bg: "#F0E5F4", fg: "var(--P)" }]),
    ov => IDC(ov, 1240, 60, 620, .3, [{ icon: "⚽", msg: "Football practice: skipped", bg: "#FFEBEE", fg: "#C62828" }, { icon: "😶", msg: "Barely talks at school", bg: "#F4F4F4" }]),
    ov => { IDC(ov, 1240, 60, 620, .3, [{ icon: "👨", who: "Uncle", msg: "Do you like your new school?", bg: "#F0E5F4" }]);
            IDC(ov, 1240, 290, 620, 1.6, [{ av: "mopi", who: "Mopi", msg: "It’s fine.", bg: "#E3F7FD" }]); }
  ]'''

COUNTRY = "Lao PDR"
COUNTRY_L = {"lo": "ສປປ ລາວ"}
LO = {
    "Tilo, 14, lives with her aunt in a village in [Oudomxay].": "Tilo ອາຍຸ 14 ປີ ອາໄສຢູ່ກັບປ້າໃນບ້ານແຫ່ງໜຶ່ງຂອງ [ອຸດົມໄຊ].",
    "The only good signal is by [the temple wall], where she joins an online study group with students from [Vientiane].": "ບ່ອນດຽວທີ່ສັນຍານດີແມ່ນຢູ່ຂ້າງ [ກຳແພງວັດ], ບ່ອນທີ່ນາງເຂົ້າຮ່ວມກຸ່ມຮຽນອອນລາຍກັບນັກຮຽນຈາກ [ວຽງຈັນ].",
    "The group helps her with maths.": "ກຸ່ມນີ້ຊ່ວຍນາງຮຽນເລກ.",
    "But when she shares a photo of her homework, two city students joke about her “village handwriting” and her old phone.": "ແຕ່ເມື່ອນາງແບ່ງປັນຮູບການບ້ານ, ນັກຮຽນໃນເມືອງສອງຄົນເວົ້າຕະຫຼົກເຍາະເຍີ້ຍ “ລາຍມືຄົນບ້ານນອກ” ແລະ ໂທລະສັບເກົ່າຂອງນາງ.",
    "Tilo stops sending answers and starts skipping the evening sessions.": "Tilo ເຊົາສົ່ງຄຳຕອບ ແລະ ເລີ່ມຂາດການຮຽນຕອນແລງ.",
    "She spends that time alone, worried she’s not good enough for the group.": "ນາງໃຊ້ເວລານັ້ນຢູ່ຄົນດຽວ, ກັງວົນວ່າຕົວເອງບໍ່ເກັ່ງພໍສຳລັບກຸ່ມ.",
    "Her aunt asks why she no longer goes to [the temple wall].": "ປ້າຖາມວ່າເປັນຫຍັງນາງຈຶ່ງບໍ່ໄປ [ກຳແພງວັດ] ອີກແລ້ວ.",
    "“The signal is bad,” Tilo says.": "“ສັນຍານບໍ່ດີ,” Tilo ເວົ້າ.",
    "She doesn’t want to admit the jokes made her feel small.": "ນາງບໍ່ຢາກຍອມຮັບວ່າຄຳຕະຫຼົກເຫຼົ່ານັ້ນເຮັດໃຫ້ນາງຮູ້ສຶກຕ່ຳຕ້ອຍ.",
    "Tilo stands by a village porch above rice terraces, looking at her phone.": "Tilo ຢືນຢູ່ຂ້າງລະບຽງເຮືອນໃນບ້ານ ເໜືອນາຂັ້ນໄດ, ເບິ່ງໂທລະສັບ.",
    "Cards show: 📍 Oudomxay, Lao PDR, signal by the temple wall, and the online study group with students from Vientiane.": "ບັດສະແດງ: 📍 ອຸດົມໄຊ, ສປປ ລາວ, ສັນຍານຂ້າງກຳແພງວັດ, ແລະ ກຸ່ມຮຽນອອນລາຍກັບນັກຮຽນຈາກວຽງຈັນ.",
    "Tilo looks down at her phone, unhappy.": "Tilo ກົ້ມເບິ່ງໂທລະສັບ, ບໍ່ມີຄວາມສຸກ.",
    "Cards show the study group chat: a photo of her homework, and jokes about her village handwriting and her old phone.": "ບັດສະແດງແຊັດກຸ່ມຮຽນ: ຮູບການບ້ານຂອງນາງ, ແລະ ຄຳຕະຫຼົກກ່ຽວກັບລາຍມືຄົນບ້ານນອກ ແລະ ໂທລະສັບເກົ່າຂອງນາງ.",
    "Tilo sits at a laptop in a dark room, thinking.": "Tilo ນັ່ງຢູ່ໜ້າແລັບທັອບໃນຫ້ອງມືດ, ກຳລັງຄິດ.",
    "Cards say: evening session skipped, and answers not sent.": "ບັດຂຽນວ່າ: ຂາດການຮຽນຕອນແລງ, ແລະ ບໍ່ໄດ້ສົ່ງຄຳຕອບ.",
    "Tilo and her aunt in the kitchen.": "Tilo ແລະ ປ້າຢູ່ໃນເຮືອນຄົວ.",
    "Her aunt asks: Why don’t you go to the temple wall anymore?": "ປ້າຖາມວ່າ: ເປັນຫຍັງບໍ່ໄປກຳແພງວັດອີກແລ້ວ?",
    "Tilo says: The signal is bad.": "Tilo ຕອບວ່າ: ສັນຍານບໍ່ດີ.",
    "What best explains what’s happening to Tilo?": "ຂໍ້ໃດອະທິບາຍສິ່ງທີ່ເກີດຂຶ້ນກັບ Tilo ໄດ້ດີທີ່ສຸດ?",
    "They were only joking, so Tilo should stop being so sensitive about it.": "ເຂົາເຈົ້າແຄ່ເວົ້າຫຼິ້ນ, ສະນັ້ນ Tilo ຄວນເຊົາອ່ອນໄຫວກັບເລື່ອງນີ້.",
    "The online group is the real problem, so Tilo should leave it for good now.": "ກຸ່ມອອນລາຍແມ່ນບັນຫາແທ້, ສະນັ້ນ Tilo ຄວນອອກຈາກກຸ່ມໄປເລີຍ.",
    "The group helps her learn, but the jokes hurt and hiding it makes it worse.": "ກຸ່ມຊ່ວຍໃຫ້ນາງຮຽນ, ແຕ່ຄຳຕະຫຼົກເຮັດໃຫ້ເຈັບ ແລະ ການປິດບັງເຮັດໃຫ້ແຍ່ລົງ.",
    "A joke can still hurt.": "ເລື່ອງຕະຫຼົກກໍສາມາດເຮັດໃຫ້ເຈັບໄດ້.",
    "Tilo has stopped joining a group that helps her learn, and she spends evenings alone.": "Tilo ເຊົາເຂົ້າຮ່ວມກຸ່ມທີ່ຊ່ວຍໃຫ້ນາງຮຽນ, ແລະ ໃຊ້ເວລາຕອນແລງຢູ່ຄົນດຽວ.",
    "That’s a sign something is wrong, not that she’s too sensitive.": "ນັ້ນແມ່ນສັນຍານວ່າມີບາງຢ່າງຜິດປົກກະຕິ, ບໍ່ແມ່ນວ່ານາງອ່ອນໄຫວເກີນໄປ.",
    "Look again: is the group the whole story?": "ລອງເບິ່ງອີກຄັ້ງ: ກຸ່ມແມ່ນທັງໝົດຂອງເລື່ອງບໍ?",
    "You spotted that the jokes hurt Tilo.": "ເຈົ້າສັງເກດເຫັນວ່າຄຳຕະຫຼົກເຮັດໃຫ້ Tilo ເຈັບ.",
    "But the group also helps her with maths and connects her with other students.": "ແຕ່ກຸ່ມກໍຊ່ວຍນາງຮຽນເລກ ແລະ ເຊື່ອມນາງກັບນັກຮຽນຄົນອື່ນ.",
    "Leaving would take that away, and she’d still have no one to talk to.": "ການອອກຈາກກຸ່ມຈະເອົາສິ່ງນັ້ນໄປ, ແລະ ນາງກໍຍັງບໍ່ມີໃຜໃຫ້ລົມນຳ.",
    "The study group supports Tilo, while the jokes and staying quiet are wearing her down.": "ກຸ່ມຮຽນສະໜັບສະໜູນ Tilo, ໃນຂະນະທີ່ຄຳຕະຫຼົກ ແລະ ການມິດງຽບກຳລັງບັ່ນທອນນາງ.",
    "Mopi, 14, lives in [Vientiane] with his parents and grandfather.": "Mopi ອາຍຸ 14 ປີ ອາໄສຢູ່ [ວຽງຈັນ] ກັບພໍ່ແມ່ ແລະ ພໍ່ຕູ້.",
    "He edits short videos for fun and helps his grandfather video-call relatives in [Champasak].": "ລາວຕັດຕໍ່ວິດີໂອສັ້ນເພື່ອຄວາມມ່ວນ ແລະ ຊ່ວຍພໍ່ຕູ້ວິດີໂອຄອລຫາຍາດພີ່ນ້ອງໃນ [ຈຳປາສັກ].",
    "In ICT class, his teacher asks who can’t stop scrolling.": "ໃນຊົ່ວໂມງ ICT, ຄູຖາມວ່າໃຜເລື່ອນໜ້າຈໍບໍ່ຢຸດແດ່.",
    "Half the class laughs and raises a hand.": "ເຄິ່ງຫ້ອງຫົວເລາະ ແລະ ຍົກມື.",
    "“It’s our choice how long we use [TikTok],” Mopi says.": "“ມັນເປັນທາງເລືອກຂອງພວກເຮົາວ່າຈະໃຊ້ [TikTok] ດົນປານໃດ,” Mopi ເວົ້າ.",
    "That night he plans to watch one video before homework.": "ຄືນນັ້ນລາວຕັ້ງໃຈເບິ່ງວິດີໂອແຕ່ອັນດຽວກ່ອນເຮັດການບ້ານ.",
    "Autoplay keeps going, and at 1 am he is still scrolling, too tired for morning football.": "ການຫຼິ້ນອັດຕະໂນມັດສືບຕໍ່ໄປເລື້ອຍໆ, ແລະ ຕອນ 1 ໂມງເຊົ້າ ລາວຍັງເລື່ອນຢູ່, ເມື່ອຍເກີນໄປສຳລັບເຕະບານຕອນເຊົ້າ.",
    "His grandfather waits at the door with his phone, hoping Mopi will help him call the relatives.": "ພໍ່ຕູ້ຖືໂທລະສັບລໍຖ້າຢູ່ປະຕູ, ຫວັງວ່າ Mopi ຈະຊ່ວຍລາວໂທຫາຍາດພີ່ນ້ອງ.",
    "“Later,” Mopi says, eyes still on the screen.": "“ຖ້າແດ່,” Mopi ເວົ້າ, ຕາຍັງຈ້ອງໜ້າຈໍ.",
    "Mopi works on his laptop at his desk.": "Mopi ເຮັດວຽກຢູ່ແລັບທັອບທີ່ໂຕະ.",
    "Cards show: 📍 Vientiane, Lao PDR, editing a short video, and Grandpa asking: Can you help me call Champasak?": "ບັດສະແດງ: 📍 ວຽງຈັນ, ສປປ ລາວ, ກຳລັງຕັດຕໍ່ວິດີໂອສັ້ນ, ແລະ ພໍ່ຕູ້ຖາມວ່າ: ຊ່ວຍພໍ່ຕູ້ໂທໄປຈຳປາສັກແດ່ໄດ້ບໍ?",
    "Mopi speaks up in class next to a classmate.": "Mopi ເວົ້າອອກມາໃນຫ້ອງຮຽນ ຢູ່ຂ້າງໝູ່ຮ່ວມຫ້ອງ.",
    "Cards say: Teacher: Who can’t stop scrolling?": "ບັດຂຽນວ່າ: ຄູ: ໃຜເລື່ອນໜ້າຈໍບໍ່ຢຸດແດ່?",
    "Half the class raises a hand.": "ເຄິ່ງຫ້ອງຍົກມື.",
    "Mopi: It’s our choice how long we use TikTok.": "Mopi: ມັນເປັນທາງເລືອກຂອງພວກເຮົາວ່າຈະໃຊ້ TikTok ດົນປານໃດ.",
    "Mopi lies on his bed at night scrolling his phone.": "Mopi ນອນຢູ່ເທິງຕຽງຕອນກາງຄືນ ເລື່ອນໂທລະສັບ.",
    "Cards say: Next video in 3…, 1:00 am, and homework not started.": "ບັດຂຽນວ່າ: ວິດີໂອຕໍ່ໄປໃນ 3…, 1:00 ໂມງເຊົ້າ, ແລະ ຍັງບໍ່ໄດ້ເລີ່ມເຮັດການບ້ານ.",
    "At night, Mopi sits on the sofa with his phone while his grandfather stands behind him.": "ຕອນກາງຄືນ, Mopi ນັ່ງເທິງໂຊຟາກັບໂທລະສັບ ໃນຂະນະທີ່ພໍ່ຕູ້ຢືນຢູ່ທາງຫຼັງ.",
    "Grandpa asks: Can we call the relatives now?": "ພໍ່ຕູ້ຖາມວ່າ: ໂທຫາຍາດພີ່ນ້ອງຕອນນີ້ໄດ້ບໍ?",
    "Mopi says: Later.": "Mopi ຕອບວ່າ: ຖ້າແດ່.",
    "In Mopi’s case, he enjoys editing videos and says screen time is his choice, but autoplay keeps him up until 1 am.": "ສຳລັບ Mopi, ລາວມັກຕັດຕໍ່ວິດີໂອ ແລະ ເວົ້າວ່າເວລາໜ້າຈໍແມ່ນທາງເລືອກຂອງລາວ, ແຕ່ການຫຼິ້ນອັດຕະໂນມັດເຮັດໃຫ້ລາວບໍ່ໄດ້ນອນຈົນ 1 ໂມງເຊົ້າ.",
    "In Mopi’s case, his grandfather needs his help to call the relatives, and half his class laughs about not being able to stop scrolling.": "ສຳລັບ Mopi, ພໍ່ຕູ້ຕ້ອງການໃຫ້ລາວຊ່ວຍໂທຫາຍາດພີ່ນ້ອງ, ແລະ ເຄິ່ງຫ້ອງຫົວເລາະເລື່ອງທີ່ເລື່ອນໜ້າຈໍບໍ່ຢຸດ.",
    "In Mopi’s case, his phone is with him in bed at night, where one video turns into many.": "ສຳລັບ Mopi, ໂທລະສັບຢູ່ກັບລາວເທິງຕຽງຕອນກາງຄືນ, ບ່ອນທີ່ວິດີໂອອັນດຽວກາຍເປັນຫຼາຍອັນ.",
    "In Mopi’s case, TikTok’s autoplay keeps going long after the one video he planned to watch.": "ສຳລັບ Mopi, ການຫຼິ້ນອັດຕະໂນມັດຂອງ TikTok ສືບຕໍ່ໄປດົນ ຫຼັງຈາກວິດີໂອອັນດຽວທີ່ລາວຕັ້ງໃຈຈະເບິ່ງ.",
    "In Mopi’s case, the ICT class talks about scrolling, but nothing at home decides when the phone goes down.": "ສຳລັບ Mopi, ຊົ່ວໂມງ ICT ເວົ້າເຖິງການເລື່ອນໜ້າຈໍ, ແຕ່ຢູ່ເຮືອນບໍ່ມີຫຍັງກຳນົດວ່າເມື່ອໃດຄວນວາງໂທລະສັບ.",
    "Editing short videos for fun": "ຕັດຕໍ່ວິດີໂອສັ້ນເພື່ອຄວາມມ່ວນ", "Video calls with relatives in Champasak": "ວິດີໂອຄອລກັບຍາດພີ່ນ້ອງໃນຈຳປາສັກ",
    "Talking about scrolling in ICT class": "ລົມກັນເລື່ອງການເລື່ອນໜ້າຈໍໃນຊົ່ວໂມງ ICT", "Autoplay until 1 am": "ຫຼິ້ນອັດຕະໂນມັດຈົນ 1 ໂມງເຊົ້າ",
    "Too tired for morning football": "ເມື່ອຍເກີນໄປສຳລັບເຕະບານຕອນເຊົ້າ", "Grandpa waiting at the door": "ພໍ່ຕູ້ລໍຖ້າຢູ່ປະຕູ",
    "e.g. Help Grandpa call first, then turn off autoplay before homework": "ເຊັ່ນ: ຊ່ວຍພໍ່ຕູ້ໂທກ່ອນ, ແລ້ວປິດການຫຼິ້ນອັດຕະໂນມັດກ່ອນເຮັດການບ້ານ",
    "Mopi, 15, moved from his village to [Vientiane] to study and lives with his uncle.": "Mopi ອາຍຸ 15 ປີ ຍ້າຍຈາກບ້ານມາ [ວຽງຈັນ] ເພື່ອຮຽນ ແລະ ອາໄສຢູ່ກັບລຸງ.",
    "Every evening, video calls keep him close to his old friends back home.": "ທຸກແລງ, ວິດີໂອຄອລເຮັດໃຫ້ລາວໃກ້ຊິດກັບໝູ່ເກົ່າທີ່ບ້ານ.",
    "Lately his old friends post photos from festivals and football games without him.": "ໄລຍະນີ້ໝູ່ເກົ່າໂພສຮູບງານບຸນ ແລະ ການແຂ່ງເຕະບານທີ່ບໍ່ມີລາວ.",
    "Mopi scrolls through every one, sometimes past midnight.": "Mopi ເລື່ອນເບິ່ງທຸກຮູບ, ບາງຄັ້ງເລີຍທ່ຽງຄືນ.",
    "He starts skipping football practice with his new class.": "ລາວເລີ່ມຂາດການຊ້ອມເຕະບານກັບຫ້ອງໃໝ່.",
    "At school he is tired and barely talks to anyone.": "ຢູ່ໂຮງຮຽນລາວເມື່ອຍ ແລະ ແທບບໍ່ລົມກັບໃຜເລີຍ.",
    "His uncle asks if he likes his new school.": "ລຸງຖາມວ່າລາວມັກໂຮງຮຽນໃໝ່ບໍ.",
    "“It’s fine,” Mopi says.": "“ກໍດີຢູ່,” Mopi ເວົ້າ.",
    "He doesn’t want to sound ungrateful for the chance to study in the city.": "ລາວບໍ່ຢາກໃຫ້ຟັງຄືວ່າບໍ່ຮູ້ບຸນຄຸນສຳລັບໂອກາດທີ່ໄດ້ມາຮຽນໃນເມືອງ.",
    "Mopi smiles at his laptop on a video call.": "Mopi ຍິ້ມໃສ່ແລັບທັອບລະຫວ່າງວິດີໂອຄອລ.",
    "Cards show: 📍 Vientiane, and old friends Vone and Kham waving from home.": "ບັດສະແດງ: 📍 ວຽງຈັນ, ແລະ ໝູ່ເກົ່າ Vone ກັບ Kham ໂບກມືຈາກບ້ານ.",
    "Mopi looks at his phone late at night.": "Mopi ເບິ່ງໂທລະສັບຕອນເດິກ.",
    "Cards show his old friends’ posts: a festival and a football game without him, and 12:30 am.": "ບັດສະແດງໂພສຂອງໝູ່ເກົ່າ: ງານບຸນ ແລະ ການແຂ່ງເຕະບານທີ່ບໍ່ມີລາວ, ແລະ 12:30 ໂມງເຊົ້າ.",
    "Mopi sits at his desk with his head in his hand.": "Mopi ນັ່ງຢູ່ໂຕະ ເອົາມືເທົ້າຫົວ.",
    "Cards say: football practice skipped, and barely talks at school.": "ບັດຂຽນວ່າ: ຂາດການຊ້ອມເຕະບານ, ແລະ ແທບບໍ່ລົມກັບໃຜຢູ່ໂຮງຮຽນ.",
    "Mopi sits on the sofa while his uncle leans over.": "Mopi ນັ່ງເທິງໂຊຟາ ໃນຂະນະທີ່ລຸງກົ້ມມາເບິ່ງ.",
    "His uncle asks: Do you like your new school?": "ລຸງຖາມວ່າ: ມັກໂຮງຮຽນໃໝ່ບໍ?",
    "Mopi says: It’s fine.": "Mopi ຕອບວ່າ: ກໍດີຢູ່.",
    "What best explains what’s happening to Mopi?": "ຂໍ້ໃດອະທິບາຍສິ່ງທີ່ເກີດຂຶ້ນກັບ Mopi ໄດ້ດີທີ່ສຸດ?",
    "Missing home is normal, so Mopi just needs some time and nothing else at all.": "ການຄິດຮອດບ້ານເປັນເລື່ອງປົກກະຕິ, ສະນັ້ນ Mopi ພຽງຕ້ອງການເວລາ ບໍ່ຕ້ອງການຫຍັງອີກ.",
    "Video calls are the real problem, so Mopi should stop calling home at night.": "ວິດີໂອຄອລແມ່ນບັນຫາແທ້, ສະນັ້ນ Mopi ຄວນເຊົາໂທກັບບ້ານຕອນກາງຄືນ.",
    "Old friends still help, but late scrolling and staying quiet are hurting him.": "ໝູ່ເກົ່າຍັງຊ່ວຍໄດ້, ແຕ່ການເລື່ອນດຶກ ແລະ ການມິດງຽບກຳລັງທຳຮ້າຍລາວ.",
    "Normal doesn’t mean nothing can help.": "ປົກກະຕິບໍ່ໄດ້ໝາຍຄວາມວ່າບໍ່ມີຫຍັງຊ່ວຍໄດ້.",
    "Missing home is real, but Mopi is losing sleep, skipping football and pulling away from his new class.": "ການຄິດຮອດບ້ານເປັນເລື່ອງແທ້, ແຕ່ Mopi ກຳລັງເສຍການນອນ, ຂາດເຕະບານ ແລະ ຫ່າງເຫີນຈາກຫ້ອງໃໝ່.",
    "That’s a sign it’s worth a closer look.": "ນັ້ນແມ່ນສັນຍານວ່າຄວນເບິ່ງໃຫ້ລະອຽດຂຶ້ນ.",
    "Look again: are the calls the whole story?": "ລອງເບິ່ງອີກຄັ້ງ: ການໂທແມ່ນທັງໝົດຂອງເລື່ອງບໍ?",
    "You spotted that something is hurting Mopi.": "ເຈົ້າສັງເກດເຫັນວ່າມີບາງຢ່າງກຳລັງທຳຮ້າຍ Mopi.",
    "But calls with his old friends are a real support.": "ແຕ່ການໂທກັບໝູ່ເກົ່າແມ່ນການສະໜັບສະໜູນທີ່ແທ້ຈິງ.",
    "Cutting them would leave him lonelier, and he still wouldn’t be talking to his uncle.": "ການຕັດມັນອອກຈະເຮັດໃຫ້ລາວໂດດດ່ຽວກວ່າເກົ່າ, ແລະ ລາວກໍຍັງບໍ່ລົມກັບລຸງຢູ່ດີ.",
    "His old friends support Mopi, while late-night scrolling and staying quiet are wearing him down.": "ໝູ່ເກົ່າສະໜັບສະໜູນ Mopi, ໃນຂະນະທີ່ການເລື່ອນຍາມເດິກ ແລະ ການມິດງຽບກຳລັງບັ່ນທອນລາວ.",
    "📍 Oudomxay, Lao PDR": "📍 ອຸດົມໄຊ, ສປປ ລາວ", "Signal by the temple wall": "ສັນຍານຂ້າງກຳແພງວັດ", "Online study group · Vientiane": "ກຸ່ມຮຽນອອນລາຍ · ວຽງຈັນ",
    "Tilo shared her homework": "Tilo ແບ່ງປັນການບ້ານ", "City student": "ນັກຮຽນໃນເມືອງ", "Village handwriting 😂": "ລາຍມືຄົນບ້ານນອກ 😂",
    "Is that phone from 2015?": "ໂທລະສັບນັ້ນແຕ່ປີ 2015 ບໍ?", "Evening session skipped": "ຂາດການຮຽນຕອນແລງ", "Answers not sent": "ບໍ່ໄດ້ສົ່ງຄຳຕອບ", "Aunt": "ປ້າ",
    "Why don’t you go to the temple wall anymore?": "ເປັນຫຍັງບໍ່ໄປກຳແພງວັດອີກແລ້ວ?", "The signal is bad.": "ສັນຍານບໍ່ດີ.", "📍 Vientiane, Lao PDR": "📍 ວຽງຈັນ, ສປປ ລາວ",
    "Editing a short video": "ກຳລັງຕັດຕໍ່ວິດີໂອສັ້ນ", "Grandpa": "ພໍ່ຕູ້", "Can you help me call Champasak?": "ຊ່ວຍພໍ່ຕູ້ໂທໄປຈຳປາສັກແດ່ໄດ້ບໍ?", "Teacher": "ຄູ",
    "Who can’t stop scrolling?": "ໃຜເລື່ອນໜ້າຈໍບໍ່ຢຸດແດ່?", "Half the class raises a hand": "ເຄິ່ງຫ້ອງຍົກມື",
    "It’s our choice how long we use TikTok.": "ມັນເປັນທາງເລືອກຂອງພວກເຮົາວ່າຈະໃຊ້ TikTok ດົນປານໃດ.", "Next video in 3…": "ວິດີໂອຕໍ່ໄປໃນ 3…", "1:00 am": "1:00 ໂມງເຊົ້າ",
    "Homework: not started": "ການບ້ານ: ຍັງບໍ່ໄດ້ເລີ່ມ", "Can we call the relatives now?": "ໂທຫາຍາດພີ່ນ້ອງຕອນນີ້ໄດ້ບໍ?", "Later.": "ຖ້າແດ່.", "📍 Vientiane": "📍 ວຽງຈັນ",
    "Video call · friends back home": "ວິດີໂອຄອລ · ໝູ່ທີ່ບ້ານ", "Vone": "Vone", "Miss you! 👋": "ຄິດຮອດເດີ! 👋", "Kham": "Kham", "Come home soon!": "ກັບບ້ານໄວໆເດີ!",
    "Festival photos": "ຮູບງານບຸນ", "Football game · without Mopi": "ແຂ່ງເຕະບານ · ບໍ່ມີ Mopi", "12:30 am": "12:30 ໂມງເຊົ້າ",
    "Football practice: skipped": "ຊ້ອມເຕະບານ: ຂາດ", "Barely talks at school": "ແທບບໍ່ລົມກັບໃຜຢູ່ໂຮງຮຽນ", "Uncle": "ລຸງ",
    "Do you like your new school?": "ມັກໂຮງຮຽນໃໝ່ບໍ?", "It’s fine.": "ກໍດີຢູ່.",
}
LOCAL = {"lo": LO}
VO_QUOTES = {"pretest": {"story4": ["af_sky", 0.98]}, "posttest": {"story4": ["am_puck", 0.98]}}


# revision 1 (ID draft from the agreed story; needs review by the ID lead and the country team)
WEB_NOTES = {
    "school": "In ICT class, half the class laughs about not being able to stop scrolling.",
    "people": "His grandfather needs his help to video-call relatives in Champasak.",
    "rules": "The class talks about scrolling, but nothing at home decides when the phone goes down.",
    "phone": "He loves editing videos, but TikTok’s autoplay keeps going long after one video.",
    "home": "At night, his phone is with him in bed, and one video turns into many."
}
VALS_THOUGHTS = ["“I feel happy when I edit my videos.”", "“I feel too tired for morning football.”"]
LOCAL.setdefault('lo', {}).update({
    "In ICT class, half the class laughs about not being able to stop scrolling.": "ໃນຊົ່ວໂມງ ICT, ເຄິ່ງໜຶ່ງຂອງຫ້ອງຫົວເລາະວ່າຢຸດເລື່ອນໜ້າຈໍບໍ່ໄດ້.",
    "His grandfather needs his help to video-call relatives in Champasak.": "ພໍ່ຕູ້ຂອງລາວຕ້ອງການໃຫ້ລາວຊ່ວຍໂທວິດີໂອຫາຍາດພີ່ນ້ອງຢູ່ຈຳປາສັກ.",
    "The class talks about scrolling, but nothing at home decides when the phone goes down.": "ໃນຫ້ອງຮຽນມີການລົມກັນເລື່ອງການເລື່ອນໜ້າຈໍ, ແຕ່ຢູ່ເຮືອນບໍ່ມີຫຍັງກຳນົດວ່າເມື່ອໃດຕ້ອງວາງໂທລະສັບ.",
    "He loves editing videos, but TikTok’s autoplay keeps going long after one video.": "ລາວມັກຕັດຕໍ່ວິດີໂອ, ແຕ່ການຫຼິ້ນອັດຕະໂນມັດຂອງ TikTok ສືບຕໍ່ໄປດົນ ຫຼັງຈາກວິດີໂອດຽວ.",
    "At night, his phone is with him in bed, and one video turns into many.": "ຕອນກາງຄືນ, ໂທລະສັບຢູ່ນຳລາວເທິງຕຽງ, ແລະ ວິດີໂອດຽວກາຍເປັນຫຼາຍວິດີໂອ.",
    "“I feel happy when I edit my videos.”": "“ຂ້ອຍມີຄວາມສຸກເວລາຕັດຕໍ່ວິດີໂອຂອງຂ້ອຍ.”",
    "“I feel too tired for morning football.”": "“ຂ້ອຍເມື່ອຍເກີນໄປສຳລັບບານເຕະຕອນເຊົ້າ.”"
})
