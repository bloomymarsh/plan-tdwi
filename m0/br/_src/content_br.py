"""Brunei (m0/br) content: stories, knowledge question, feedback and the lesson activities built on the story.
Source: contextualized story table (Brunei row, 23 Dec). Story, question and feedback text are verbatim from the table.
Lesson activity wording (rings notes, mark cards, plan example), the overlay cards and the friends' names Faiz and Aiman
are an ID adaptation of the Brunei story; they need review by the ID lead and the Brunei country team.
Pictures reuse existing Mopi/Tilo scenes from m0/th and m0/id (no new scenes generated).
[Brackets] mark names country teams may change; they show without brackets on screen."""

PRE_STORY = [
    "Tilo lives with her mother and grandmother in [Seria]. Her class WhatsApp group is where homework, jokes and plans are shared, and her friend Dewi always checks on her.",
    "One evening, a classmate sent a candid photo of Tilo with a laughing emoji. Within minutes, several classmates react.",
    "Tilo leaves the chat and can’t sleep. The next morning, she skips school, saying she has a stomach ache.",
    "She doesn’t mention the photo. She worries her mother will take her phone to school and teachers will make it “a big thing.”",
]
PRE_ALT = [
    "Tilo relaxes on her bed and holds up her phone. The class WhatsApp group: Dewi asks if Tilo finished the maths homework, and a classmate asks about plans for Saturday.",
    "Close-up of Tilo staring at her phone in shock. A classmate posted a candid photo of her with a laughing emoji, and it has 12 reactions in 5 minutes.",
    "Morning. Tilo hides under her blanket. Her phone lies face down on the bedside table: 15 notifications, and Dewi asks: u ok? Her mother calls from outside the door: Let’s go to school! Tilo answers: My stomach hurts.",
    "A closer look at Tilo under her blanket. She imagines her mother taking her phone to school and showing it to her teacher.",
]
PRE_IMG = {"s1": "m0/th/pretest/img/s1.webp", "s2": "m0/th/pretest/img/s2.webp", "s3": "pre_s3.png", "s4": "pre_s4.png"}
PRE_EXTRA_IMG = {"phone_tilo": "phone_tilo.webp"}   # transparent phone-in-hand card for story 1
PRE_K = {
    "question": "What best explains what’s happening to Tilo?",
    "options": [
        "It was only a joke, so Tilo just needs to stop taking it so seriously.",
        "The class group chat is the real problem, so Tilo should leave it for good.",
        "Dewi and the chat help, but the photo hurts and hiding it makes it worse.",
    ],
    "feedback": [
        ("Not quite", "A joke can still hurt.",
         "When something online starts affecting your sleep or school, it’s worth a closer look. Tilo staying home is a sign that something is wrong, not that she’s too sensitive."),
        ("Almost", "Is it the whole chat,\nor one post in it?",
         "You spotted the harm. But the class chat still helps Tilo with homework, and Dewi checks on her. The problem is the edited photo, not the group itself."),
        ("That’s right!", "You saw how the pieces fit together.",
         "Good thinking. Dewi and the class chat support Tilo, while the edited photo and staying quiet are wearing her down. Seeing this clearly is the first step to digital thriving."),
    ],
}

LESSON_STORY = [
    "Mopi lives in [Bandar Seri Begawan] with his parents and grandmother. At school, phones stay in lockers, and he loves break-time football with his friends.",
    "After school he catches up on the class group chat, and video calls his cousin in [Kuala Belait] to talk about his day at school.",
    "At night he does homework with his phone beside him, looking up maths explanations on YouTube and checking [TikTok] after every question. One video autoplays into the next, and at midnight his maths is still unfinished.",
    "His father walks in. “It’s past your phone time, and your homework is still blank. Give me your phone and do your work.” Mopi nods, feels lazy, and doesn’t go back to his homework.",
]
LESSON_ALT = [
    "Mopi plays football with his friends at break time. Beside him, his phone waits in his locker, showing 15:00 over a photo of Mopi, his father, his mother and his grandmother.",
    "Mopi sits on the sofa holding up his phone. On the screen, his cousin waves on a video call.",
    "At night, Mopi sits at his desk scrolling his phone while his maths homework stays open on the laptop. The clock shows midnight.",
    "At night, Mopi’s father stands in the bedroom doorway, frowning softly, with his hand out. Mopi turns from his desk, looking sad, and holds out his phone.",
]
LESSON_IMG = {"st1": "lesson_st1.png", "st2": "lesson_st2.png", "st3": "lesson_st3.png",
              "st4": "lesson_st4.png", "st5": "m0/th/lesson/img/st5.webp", "vals": "lesson_vals.png", "plans": "lesson_plan.png", "ecob": "grad_bg.png"}
LESSON_EXTRA_IMG = {"clock": "clock3d.webp", "mopi_happy": "mopi_happy.webp", "bubble": "bubble.webp", "ic3_heart": "ic3_heart.webp", "ic3_mag": "ic3_mag.webp", "ic3_compass": "ic3_compass.webp",
                    "why_vals": "why_vals.webp", "duo_fist": "duo_fist.webp", "web_bg": "web_bg.webp", "mopi_cross": "mopi_cross.webp"}
LESSON_BRIDGE_ALT = None
RINGS_MOPI = {
    "me": "In Mopi’s case, he feels happy when he watches football clips and calls his cousin, and he feels lazy and tired after late-night scrolling.",
    "people": "In Mopi’s case, his friends and cousin keep him connected, and his father takes the phone instead of talking with him about it.",
    "places": "In Mopi’s case, phones stay in lockers at school, so he catches up after school, and at home the phone sits beside his homework.",
    "platforms": "In Mopi’s case, TikTok plays one video after another, so it’s hard to stop.",
    "rules": "In Mopi’s case, there are phone limits at school and at home, but nobody talks about how he uses it.",
}
MARK_CARDS = [
    ("Video calls with his cousin in Kuala Belait", "star"), ("Football with friends during the school’s no-phone break time", "star"), ("Class group chat for group homework", "star"),
    ("Autoplay videos during study time", "bang"), ("Stopping homework once his phone is taken", "bang"), ("Sneaking the phone back after it’s taken", "bang"),
]
# revision 1 screens built on the Brunei story (ID drafts, need review)
WEB_NOTES = {   # what each icon on the "Many things shape our digital life" collage reveals
    "school": "School limits Mopi’s access to his phone and makes room for his love of football.",
    "people": "His friends and cousin keep him connected, and his father takes his phone when time is up.",
    "rules": "There are phone limits at school and at home, but nobody talks with Mopi about how he uses it.",
    "phone": "YouTube helps him with maths, but TikTok plays one video after another.",
    "home": "At home, his phone sits right beside his homework.",
}
VALS_THOUGHTS = ["“I feel happy when I call my cousin.”", "“I get tired when I do my homework.”", "But what are my values?"]
VALS_NARR = "Now Mopi knows that our feelings, body and values are part of the ecosystem too. He realises he doesn’t know his values yet."
PLANS_CHIP = "Opens his calendar app to plan his values to-do list"
PLANS_NARR = "Mopi now knows which values can help his digital wellbeing. He plans to work on them over the next 5 days."
PLAN_MOPI_PH = "e.g. Charge my phone outside my room during homework"

POST_STORY = [
    "Mopi, 16, lives in [Bandar Seri Begawan] with his parents and his sister, Aina. Most nights he plays [online game] with friends from school.",
    "His parents check Aina’s phone every night and remind her about strangers. Nobody ever asks Mopi about his games.",
    "A player offers him rare items for a “small deposit.” Mopi pays with his savings. The items never come, and the player blocks him.",
    "He stays up late, angry and embarrassed, and tells no one. “If I say something, they’ll just ban the game,” he thinks.",
]
POST_ALT = [
    "Mopi sits on his bed playing a game on his phone, smiling. Squad chat: Faiz: Online tonight? Aiman: Let’s finish the raid! Mopi: On my way!",
    "The family at home. His mother checks Aina’s phone and says: Be careful with strangers, Aina. A card says nobody asks about Mopi’s games.",
    "Close-up of Mopi looking shocked at his phone. A player offers rare items for a small deposit. Then: Paid with savings. The player blocked you.",
    "Mopi sits in a dark room late at night, phone in hand. He thinks: If I say something, they’ll just ban the game.",
]
POST_IMG = {"s1": "m0/id/posttest/img/s1.webp", "s2": "m0/id/lesson/img/st4.webp", "s3": "m0/id/posttest/img/s2.webp", "s4": "m0/id/posttest/img/s3.webp"}
POST_K = {
    "question": "What best explains what’s happening to Mopi?",
    "options": [
        "It’s only a game, so losing some savings online doesn’t really matter much.",
        "Online games are the real problem, so Mopi’s parents should ban them now.",
        "Friends and games help, but the scam hurts and silence makes it worse.",
    ],
    "feedback": [
        ("Not quite", "A game can still cause real harm.",
         "Mopi lost his savings and his sleep, and he’s carrying it alone. Online and offline life are connected."),
        ("Almost", "Look again: would a ban fix it?",
         "You spotted that something is hurting Mopi. But gaming is also time with his friends, and a ban would make him even less likely to tell anyone next time."),
        ("That’s right!", "You saw how the pieces fit together.",
         "Good thinking. His friends support Mopi, while the scam and staying silent are making things worse. Seeing this clearly is the first step to digital thriving."),
    ],
}

# Overlays: small animated cards on the story pictures (aria-hidden; the picture alt text carries the same words).
PRE_OV = r'''[
    ov => { const c = D(el("div", "ov", "left:300px;top:60px;width:537px;height:694px"), .2); ov.appendChild(c);
            const im = el("img", null, "position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0 16px 30px rgba(0,0,0,.28))"); im.src = IMG.phone_tilo; im.alt = ""; c.appendChild(im);
            const scr = el("div", null, "position:absolute;left:114px;top:41px;width:290px;height:598px;transform:rotate(-7.13deg);border-radius:26px;overflow:hidden;background:#EFEAE2;display:flex;flex-direction:column;font-family:PJS,Arial");
            c.appendChild(scr);
            const hd = el("div", null, "padding:50px 18px 12px;background:#F0E5F4;display:flex;align-items:center;gap:14px"); scr.appendChild(hd);
            hd.appendChild(txt("div", null, "width:52px;height:52px;border-radius:50%;background:var(--P);color:#fff;font-size:26px;display:flex;align-items:center;justify-content:center;flex:none", "💬"));
            hd.appendChild(txt("div", null, "font-size:22px;font-weight:800;color:var(--P);line-height:1.2", "Class WhatsApp group"));
            const bd = el("div", null, "padding:22px 18px;display:flex;flex-direction:column;gap:16px"); scr.appendChild(bd);
            [["Dewi", "Done with the maths homework?", .9], ["Classmate", "Plans for Saturday?", 1.6]].forEach(([w, m, d]) => {
              const b = D(el("div", null, "align-self:flex-start;max-width:290px;background:#fff;border-radius:6px 22px 22px 22px;padding:12px 16px;box-shadow:0 2px 4px rgba(0,0,0,.08)"), d);
              b.appendChild(txt("div", null, "font-size:17px;font-weight:800;color:var(--P);margin-bottom:4px", w)); b.appendChild(txt("div", null, "font-size:21px;font-weight:600;color:#212121;line-height:1.3", m)); bd.appendChild(b); }); },
    ov => { IDC(ov, 1240, 60, 620, .2, [{ icon: "📷", who: "Classmate", msg: "Photo of Tilo 😂", bg: "#E3F7FD" }]);
            IDC(ov, 1240, 300, 620, 2.0, [{ icon: "🔔", msg: "12 reactions in 5 minutes", big: 1, bg: "#FFEBEE", fg: "#C62828" }]); },
    ov => { IDC(ov, 330, 320, 470, .3, [{ icon: "🔔", msg: "15 notifications", big: 1, bg: "#FFEBEE", fg: "#C62828" }, { av: "av_fah", who: "Dewi", msg: "u ok?" }]);
            IDC(ov, 1260, 60, 600, 1.6, [{ icon: "🚪", who: "Mum, outside the door", msg: "Let’s go to school!", bg: "#F0E5F4" }]);
            IDC(ov, 880, 250, 360, 2.8, [{ av: "av_tilo", who: "Tilo", msg: "My stomach hurts…", bg: "#E3F7FD" }]); },
    () => {}
  ]'''
LESSON_OV = r'''[
    ov => { ov.appendChild(D(txt("div", "tagname", "left:960px;top:84px", "📍 Bandar Seri Begawan, Brunei"), .1)); },
    () => {},
    ov => { const ck = D(el("img", null, "position:absolute;left:380px;top:96px;width:240px;height:240px;filter:drop-shadow(0 12px 18px rgba(0,0,0,.4)) brightness(.86)"), .3); ck.src = IMG.clock; ck.alt = ""; ov.appendChild(ck); },
    () => {},
    () => {}
  ]'''
POST_OV = r'''[
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "🎮", msg: "Squad chat", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { av: "av_shone", who: "Faiz", msg: "Online tonight?" },
                                      { av: "av_bank2", who: "Aiman", msg: "Let’s finish the raid!" }, { av: "mopi", who: "Mopi", msg: "On my way!", bg: "#E3F7FD" }]),
    ov => { IDC(ov, 1240, 60, 620, .2, [{ icon: "📱", who: "Mother", msg: "Be careful with strangers, Aina.", bg: "#F0E5F4" }]);
            IDC(ov, 1240, 330, 620, 2.0, [{ icon: "🎮", msg: "Nobody asks about Mopi’s games", bg: "#F4F4F4" }]); },
    ov => { IDC(ov, 1240, 60, 620, .2, [{ icon: "👤", who: "Player", msg: "Rare items for a “small deposit” 👉", bg: "#E3F7FD" }, { icon: "💸", msg: "Paid with savings", bg: "#F4F4F4" }]);
            IDC(ov, 1240, 420, 620, 2.6, [{ icon: "⛔", msg: "The player blocked you", big: 1, bg: "#FFEBEE", fg: "#C62828" }]); },
    ov => { IDT(ov, 1180, 60, 700, .4, "“If I say something, they’ll just ban the game.”");
            IDC(ov, 1240, 290, 620, 1.8, [{ icon: "🕐", msg: "1:30 am · angry and embarrassed", bg: "#F4F4F4" }]); }
  ]'''

# Bahasa Melayu (Brunei) for the Brunei story lines and the course lines that name Mopi or Tilo. Native review needed.
MS = {
    # revision 1: lesson
    "START: Know Yourself – Introduction": "START: Kenali Dirimu – Pengenalan",
    "By this module, you will be able to:": "Melalui modul ini, kamu akan dapat:",
    "Tell how technology, relationships, environments, and personal values interact to influence digital wellbeing, and tell apart choices that support digital thriving from those that challenge it": "Menerangkan bagaimana teknologi, hubungan, persekitaran dan nilai peribadi saling mempengaruhi kesejahteraan digital, dan membezakan pilihan yang menyokong kesejahteraan digital daripada pilihan yang mencabarnya",
    "Rank your personal values and relate them to the intentional digital choices you make": "Menyusun nilai peribadimu dan mengaitkannya dengan pilihan digital yang kamu buat dengan sengaja",
    "Show willingness to adopt small digital habits that support your wellbeing": "Menunjukkan kesediaan untuk mengamalkan tabiat digital kecil yang menyokong kesejahteraanmu",
    "Go to Fun Facts": "Pergi ke Fakta Menarik", "Go to Why?": "Pergi ke Kenapa?", "Go to Myth or Fact?": "Pergi ke Mitos atau Fakta?",
    "Back to LMS": "Kembali ke LMS", "Back to Introduction": "Kembali ke Pengenalan",
    "1 of 4": "1 daripada 4", "2 of 4": "2 daripada 4", "3 of 4": "3 daripada 4", "4 of 4": "4 daripada 4",
    "Myth": "Mitos", "Fact": "Fakta", "See feedback": "Lihat maklum balas",
    "Actually,\nthat’s a myth!": "Sebenarnya,\nitu mitos!", "Actually,\nthat’s a fact!": "Sebenarnya,\nitu fakta!",
    "You’re right,\nthat’s a myth!": "Betul,\nitu mitos!", "You’re right,\nthat’s a fact!": "Betul,\nitu fakta!",
    "Actually, that’s a myth!": "Sebenarnya, itu mitos!", "Actually, that’s a fact!": "Sebenarnya, itu fakta!",
    "You’re right, that’s a myth!": "Betul, itu mitos!", "You’re right, that’s a fact!": "Betul, itu fakta!",
    "Myth or fact? 1 of 4.": "Mitos atau fakta? 1 daripada 4.", "Myth or fact? 2 of 4.": "Mitos atau fakta? 2 daripada 4.",
    "Myth or fact? 3 of 4.": "Mitos atau fakta? 3 daripada 4.", "Myth or fact? 4 of 4.": "Mitos atau fakta? 4 daripada 4.",
    "Mopi lives in [Bandar Seri Begawan] with his parents and grandmother.": "Mopi tinggal di [Bandar Seri Begawan] bersama ibu bapa dan neneknya.",
    "After school he catches up on the class group chat, and video calls his cousin in [Kuala Belait] to talk about his day at school.": "Selepas sekolah, dia membaca sembang kumpulan kelas, dan membuat panggilan video dengan sepupunya di [Kuala Belait] untuk bercerita tentang harinya di sekolah.",
    "At night he does homework with his phone beside him, looking up maths explanations on YouTube and checking [TikTok] after every question.": "Pada waktu malam, dia membuat kerja rumah dengan telefon di sebelahnya, mencari penerangan matematik di YouTube dan membuka [TikTok] selepas setiap soalan.",
    "Mopi nods, feels lazy, and doesn’t go back to his homework.": "Mopi mengangguk, berasa malas, dan tidak menyambung kerja rumahnya.",
    "Mopi plays football with his friends at break time.": "Mopi bermain bola sepak dengan kawan-kawannya pada waktu rehat.",
    "Beside him, his phone waits in his locker, showing 15:00 over a photo of Mopi, his father, his mother and his grandmother.": "Di sebelahnya, telefonnya menunggu di dalam lokar, menunjukkan 15:00 di atas gambar Mopi, bapanya, ibunya dan neneknya.",
    "Mopi sits on the sofa holding up his phone.": "Mopi duduk di sofa sambil mengangkat telefonnya.",
    "On the screen, his cousin waves on a video call.": "Di skrin, sepupunya melambai dalam panggilan video.",
    "At night, Mopi sits at his desk scrolling his phone while his maths homework stays open on the laptop.": "Pada waktu malam, Mopi duduk di mejanya menatal telefonnya sementara kerja rumah matematiknya masih terbuka di komputer riba.",
    "The clock shows midnight.": "Jam menunjukkan tengah malam.",
    "At night, Mopi’s father stands in the bedroom doorway, frowning softly, with his hand out.": "Pada waktu malam, bapa Mopi berdiri di muka pintu bilik, sedikit berkerut, sambil menghulurkan tangannya.",
    "Mopi turns from his desk, looking sad, and holds out his phone.": "Mopi berpaling dari mejanya dengan wajah sedih dan menghulurkan telefonnya.",
    "Many things shape our digital life": "Banyak perkara membentuk kehidupan digital kita",
    "Tap the icons to see what influences Mopi’s digital wellbeing.": "Ketik ikon untuk melihat apa yang mempengaruhi kesejahteraan digital Mopi.",
    "What’s actually happening to Mopi?": "Apa sebenarnya yang berlaku kepada Mopi?",
    "School limits Mopi’s access to his phone and makes room for his love of football.": "Sekolah mengehadkan penggunaan telefon Mopi dan memberi ruang untuk minatnya terhadap bola sepak.",
    "His friends and cousin keep him connected, and his father takes his phone when time is up.": "Kawan-kawan dan sepupunya membuatkan dia rasa terhubung, dan bapanya mengambil telefonnya apabila masa sudah tamat.",
    "There are phone limits at school and at home, but nobody talks with Mopi about how he uses it.": "Ada had penggunaan telefon di sekolah dan di rumah, tetapi tiada sesiapa yang berbincang dengan Mopi tentang cara dia menggunakannya.",
    "YouTube helps him with maths, but TikTok plays one video after another.": "YouTube membantunya dalam matematik, tetapi TikTok memainkan satu video demi satu video.",
    "At home, his phone sits right beside his homework.": "Di rumah, telefonnya berada betul-betul di sebelah kerja rumahnya.",
    "The layers of influence in our Digital Wellbeing Ecosystem": "Lapisan pengaruh dalam Ekosistem Kesejahteraan Digital kita",
    "Click each layer to explore it": "Klik setiap lapisan untuk menerokainya",
    "How each layer shapes your digital wellbeing will be shown here.": "Bagaimana setiap lapisan membentuk kesejahteraan digitalmu akan ditunjukkan di sini.",
    "How each layer shapes Mopi’s digital wellbeing will be shown here.": "Bagaimana setiap lapisan membentuk kesejahteraan digital Mopi akan ditunjukkan di sini.",
    "Our feelings, body, and values": "Perasaan, tubuh dan nilai kita",
    "Where you are changes how and when you use your digital tools, such as phones, laptops and tablets.": "Di mana kamu berada mengubah bagaimana dan bila kamu menggunakan alat digitalmu, seperti telefon, komputer riba dan tablet.",
    "In Mopi’s case, he feels happy when he watches football clips and calls his cousin, and he feels lazy and tired after late-night scrolling.": "Dalam kes Mopi, dia berasa gembira apabila menonton klip bola sepak dan menelefon sepupunya, dan dia berasa malas serta letih selepas menatal hingga lewat malam.",
    "In Mopi’s case, there are phone limits at school and at home, but nobody talks about how he uses it.": "Dalam kes Mopi, ada had penggunaan telefon di sekolah dan di rumah, tetapi tiada sesiapa yang bercakap tentang cara dia menggunakannya.",
    "Great job! Now that you know what shapes digital wellbeing, help Mopi spot when technology helps him and when it doesn’t.": "Syabas! Sekarang kamu tahu apa yang membentuk kesejahteraan digital, bantu Mopi mengenal pasti bila teknologi membantunya dan bila tidak.",
    "Support ★ or Challenge ⚠️": "Sokongan ★ atau Cabaran ⚠️", "You put the Support symbol": "Kamu letak simbol Sokongan", "You put the Challenge symbol": "Kamu letak simbol Cabaran",
    "Which activities show how technology supports or challenges Mopi’s digital wellbeing?": "Aktiviti manakah yang menunjukkan bagaimana teknologi menyokong atau mencabar kesejahteraan digital Mopi?",
    "Pick the star symbol and put it on the circle of a card that shows support.": "Pilih simbol bintang dan letakkannya pada bulatan kad yang menunjukkan sokongan.",
    "Pick the exclamation mark symbol and put it on the circle of a card that shows a challenge.": "Pilih simbol tanda seru dan letakkannya pada bulatan kad yang menunjukkan cabaran.",
    "Pick a symbol": "Pilih simbol",
    "Football with friends during the school’s no-phone break time": "Bola sepak bersama kawan semasa waktu rehat tanpa telefon di sekolah",
    "Class group chat for group homework": "Sembang kumpulan kelas untuk kerja rumah berkumpulan",
    "Autoplay videos during study time": "Video main automatik semasa waktu belajar",
    "Stopping homework once his phone is taken": "Berhenti membuat kerja rumah sebaik telefonnya diambil",
    "“I feel happy when I call my cousin.”": "“Aku rasa gembira apabila aku menelefon sepupuku.”",
    "“I get tired when I do my homework.”": "“Aku rasa letih apabila aku membuat kerja rumah.”",
    "But what are my values?": "Tetapi apakah nilai-nilaiku?",
    "Now Mopi knows that our feelings, body and values are part of the ecosystem too.": "Sekarang Mopi tahu bahawa perasaan, tubuh dan nilai kita juga sebahagian daripada ekosistem.",
    "He realises he doesn’t know his values yet.": "Dia sedar bahawa dia belum tahu nilai-nilainya.",
    "Mopi’s values": "Nilai-nilai Mopi", "Mopi plans his week": "Mopi merancang minggunya", "Great job": "Syabas",
    "Why is knowing your values important?": "Kenapa penting untuk mengetahui nilai-nilaimu?",
    "Knowing your values helps you make good choices online, even when no adult is watching.": "Mengetahui nilai-nilaimu membantumu membuat pilihan yang baik dalam talian, walaupun tiada orang dewasa yang memerhati.",
    "Help Mopi pick five values that matter most in his situation": "Bantu Mopi memilih lima nilai yang paling penting dalam situasinya",
    "Pick five values that matter most to you": "Pilih lima nilai yang paling penting bagimu",
    "Opens his calendar app to plan his values to-do list": "Membuka aplikasi kalendar untuk merancang senarai tugasan nilai-nilainya",
    "Mopi now knows which values can help his digital wellbeing.": "Mopi kini tahu nilai-nilai mana yang boleh membantu kesejahteraan digitalnya.",
    "He plans to work on them over the next 5 days.": "Dia merancang untuk mengamalkannya dalam 5 hari akan datang.",
    "Drag or click each value and drop it on a day of the week.": "Seret atau klik setiap nilai dan letakkannya pada satu hari dalam minggu ini.",
    "What would these values look like in your next 5 days?": "Bagaimana nilai-nilai ini dalam 5 hari kamu yang akan datang?",
    "Your top 5 values": "5 nilai utamamu",
    "NOW IT’S": "SEKARANG", "YOUR TURN!": "GILIRAN KAMU!", "Now it’s your turn!": "Sekarang giliran kamu!",
    "Just like Mopi, your values are your compass": "Sama seperti Mopi, nilai-nilaimu ialah kompasmu",
    "You already know how values help you make good choices online, even when no adult is watching.": "Kamu sudah tahu bagaimana nilai membantumu membuat pilihan yang baik dalam talian, walaupun tiada orang dewasa yang memerhati.",
    "Now let’s explore your values and plan how you’ll live them over the next 5 days!": "Sekarang mari terokai nilai-nilaimu dan rancang bagaimana kamu akan mengamalkannya dalam 5 hari akan datang!",
    "He is being himself, being genuine, and he knows who he is.": "Dia menjadi dirinya sendiri, ikhlas, dan dia tahu siapa dirinya.",
    "He is intentional about his time and focus.": "Dia sengaja memilih bagaimana masa dan tumpuannya digunakan.",
    "He builds close relationships with friends and family.": "Dia membina hubungan rapat dengan kawan dan keluarga.",
    "He accepts himself for who he is and looks after his mental health and confidence.": "Dia menerima dirinya seadanya dan menjaga kesihatan mental serta keyakinan dirinya.",
    "He appreciates his life and the things he has.": "Dia menghargai kehidupannya dan apa yang dia miliki.",
    "He works hard at school and takes steps toward his future career.": "Dia belajar bersungguh-sungguh di sekolah dan melangkah ke arah kerjaya masa depannya.",
    "He thinks for himself and makes his own decisions.": "Dia berfikir sendiri dan membuat keputusannya sendiri.",
    "He stands up for what is right and fair.": "Dia mempertahankan apa yang betul dan adil.",
    "He is considerate, helpful and caring, to himself and to others.": "Dia bertimbang rasa, suka menolong dan prihatin, terhadap diri sendiri dan orang lain.",
    "He considers new ideas, listens to others, and keeps learning and growing.": "Dia mempertimbangkan idea baharu, mendengar orang lain, dan terus belajar serta berkembang.",
    "He takes care of his body, including sleep, food and movement.": "Dia menjaga tubuhnya, termasuk tidur, makan dan bergerak.",
    "He is present in the moment and gives people his full attention.": "Dia hadir pada saat ini dan memberi orang lain perhatian penuhnya.",
    "He keeps his boundaries, respects other people’s, and protects himself.": "Dia menjaga batasannya, menghormati batasan orang lain, dan melindungi dirinya.",
    "He leans into his faith, spirituality or enlightenment.": "Dia mendekatkan diri kepada agama, kerohanian atau pencerahannya.",
    "Tap a card to see what it means. There are no right or wrong answers.": "Ketik kad untuk melihat maksudnya. Tiada jawapan betul atau salah.",
    # revision 1 (25 Dec): new and changed lines
    "Tilo lives with her mother and grandmother in [Seria].": "Tilo tinggal bersama ibu dan neneknya di [Seria].",
    "Tilo leaves the chat and can’t sleep.": "Tilo keluar daripada sembang itu dan tidak dapat tidur.",
    "The next morning, she skips school, saying she has a stomach ache.": "Keesokan paginya, dia tidak pergi ke sekolah dengan alasan dia sakit perut.",
    "Is it the whole chat,\nor one post in it?": "Adakah ia seluruh sembang itu,\natau satu hantaran di dalamnya?",
    "Is it the whole chat, or one post in it?": "Adakah ia seluruh sembang itu, atau satu hantaran di dalamnya?",
    "15 notifications": "15 pemberitahuan", "u ok?": "ok tak?", "Mum, outside the door": "Ibu, di luar pintu",
    "Let’s go to school!": "Jom pergi sekolah!", "My stomach hurts…": "Perutku sakit…",
    "Tilo relaxes on her bed and holds up her phone.": "Tilo bersantai di atas katil dan mengangkat telefonnya.",
    "Morning.": "Pagi.", "Tilo hides under her blanket.": "Tilo bersembunyi di bawah selimutnya.",
    "Her phone lies face down on the bedside table: 15 notifications, and Dewi asks: u ok?": "Telefonnya tertiarap di atas meja sisi katil: 15 pemberitahuan, dan Dewi bertanya: ok tak?",
    "Her mother calls from outside the door: Let’s go to school!": "Ibunya memanggil dari luar pintu: Jom pergi sekolah!",
    "Tilo answers: My stomach hurts.": "Tilo menjawab: Perutku sakit.",
    "A closer look at Tilo under her blanket.": "Gambar lebih dekat Tilo di bawah selimutnya.",
    "She imagines her mother taking her phone to school and showing it to her teacher.": "Dia membayangkan ibunya membawa telefonnya ke sekolah dan menunjukkannya kepada gurunya.",
    # pre-test
    "Tilo, 14, lives with her mother and grandmother in [Seria].": "Tilo, 14 tahun, tinggal bersama ibu dan neneknya di [Seria].",
    "Her class WhatsApp group is where homework, jokes and plans are shared, and her friend Dewi always checks on her.": "Kumpulan WhatsApp kelasnya ialah tempat kerja rumah, gurauan dan rancangan dikongsi, dan kawannya Dewi sentiasa bertanya khabar tentangnya.",
    "One evening, a classmate sent a candid photo of Tilo with a laughing emoji.": "Pada suatu petang, seorang rakan sekelas menghantar gambar candid Tilo dengan emoji ketawa.",
    "Within minutes, several classmates react.": "Dalam beberapa minit, beberapa rakan sekelas memberi reaksi.",
    "Tilo leaves the chat, but she can’t sleep.": "Tilo keluar daripada sembang itu, tetapi dia tidak dapat tidur.",
    "The next morning, she tells her mother she has a stomach ache so she can stay home.": "Keesokan paginya, dia memberitahu ibunya bahawa dia sakit perut supaya dia boleh tinggal di rumah.",
    "She doesn’t mention the photo.": "Dia tidak menyebut tentang gambar itu.",
    "She worries her mother will take her phone to school and teachers will make it “a big thing.”": "Dia bimbang ibunya akan membawa telefonnya ke sekolah dan guru-guru akan menjadikannya “perkara besar.”",
    "Tilo relaxes on her bed with her phone.": "Tilo bersantai di atas katil dengan telefonnya.",
    "The class WhatsApp group: Dewi asks if Tilo finished the maths homework, and a classmate asks about plans for Saturday.": "Kumpulan WhatsApp kelas: Dewi bertanya sama ada Tilo sudah siap kerja rumah matematik, dan seorang rakan sekelas bertanya tentang rancangan hari Sabtu.",
    "Close-up of Tilo staring at her phone in shock.": "Gambar dekat Tilo merenung telefonnya dengan terkejut.",
    "A classmate posted a candid photo of her with a laughing emoji, and it has 12 reactions in 5 minutes.": "Seorang rakan sekelas menghantar gambar candidnya dengan emoji ketawa, dan ia mendapat 12 reaksi dalam 5 minit.",
    "At night, Tilo sits on her bed, unable to sleep.": "Pada waktu malam, Tilo duduk di atas katil, tidak dapat tidur.",
    "A message says Tilo left the group.": "Satu mesej berbunyi Tilo telah keluar daripada kumpulan.",
    "In the morning she tells her mother: I have a stomach ache.": "Pada waktu pagi dia memberitahu ibunya: Aku sakit perut.",
    "Tilo and her mother in the kitchen.": "Tilo dan ibunya di dapur.",
    "Tilo thinks: If I tell her, she’ll take my phone to school.": "Tilo berfikir: Kalau aku beritahu Ibu, Ibu akan bawa telefonku ke sekolah.",
    "What best explains what’s happening to Tilo?": "Apakah yang paling tepat menerangkan apa yang berlaku kepada Tilo?",
    "It was only a joke, so Tilo just needs to stop taking it so seriously.": "Itu cuma gurauan, jadi Tilo hanya perlu berhenti mengambilnya terlalu serius.",
    "The class group chat is the real problem, so Tilo should leave it for good.": "Sembang kumpulan kelas ialah masalah sebenar, jadi Tilo patut keluar terus.",
    "Dewi and the chat help, but the photo hurts and hiding it makes it worse.": "Dewi dan sembang itu membantu, tetapi gambar itu menyakitkan dan menyembunyikannya memburukkan keadaan.",
    "When something online starts affecting your sleep or school, it’s worth a closer look.": "Apabila sesuatu dalam talian mula menjejaskan tidur atau persekolahanmu, ia patut diteliti dengan lebih dekat.",
    "Tilo staying home is a sign that something is wrong, not that she’s too sensitive.": "Tilo tinggal di rumah ialah tanda ada sesuatu yang tidak kena, bukan tanda dia terlalu sensitif.",
    "Look again: is it the whole chat, or one post in it?": "Lihat semula: adakah masalahnya seluruh sembang itu, atau satu hantaran di dalamnya?",
    "You spotted the harm.": "Kamu nampak kesan buruknya.",
    "But the class chat still helps Tilo with homework, and Dewi checks on her.": "Tetapi sembang kelas masih membantu Tilo dengan kerja rumah, dan Dewi bertanya khabar tentangnya.",
    "The problem is the edited photo, not the group itself.": "Masalahnya ialah gambar yang disunting itu, bukan kumpulan itu sendiri.",
    "Dewi and the class chat support Tilo, while the edited photo and staying quiet are wearing her down.": "Dewi dan sembang kelas menyokong Tilo, manakala gambar yang disunting dan sikap berdiam diri melemahkan semangatnya.",
    "Class WhatsApp group": "Kumpulan WhatsApp kelas", "Dewi": "Dewi", "Done with the maths homework?": "Dah siap kerja rumah matematik?",
    "Classmate": "Rakan sekelas", "Plans for Saturday?": "Ada rancangan hari Sabtu?", "Photo of Tilo 😂": "Gambar Tilo 😂",
    "12 reactions in 5 minutes": "12 reaksi dalam 5 minit", "Tilo left the group": "Tilo keluar daripada kumpulan", "2:10 am · still awake": "2.10 pagi · masih berjaga",
    "Mum, I have a stomach ache.": "Ibu, aku sakit perut.", "“If I tell her, she’ll take my phone to school.”": "“Kalau aku beritahu Ibu, Ibu akan bawa telefonku ke sekolah.”",
    "We’ll come back to Tilo’s story at the end of this module, and you can see if your thinking has changed.": "Kita akan kembali kepada cerita Tilo pada akhir modul ini, dan kamu boleh lihat sama ada pemikiranmu telah berubah.",
    "Tilo": "Tilo",
    # lesson
    "Mopi, 15, lives in [Bandar Seri Begawan] with his parents and grandmother.": "Mopi, 15 tahun, tinggal di [Bandar Seri Begawan] bersama ibu bapa dan neneknya.",
    "At school, phones stay in lockers, and he loves break-time football with his friends.": "Di sekolah, telefon disimpan di dalam loker, dan dia suka bermain bola sepak bersama kawan-kawan semasa rehat.",
    "After school he catches up on the class group chat, football highlights and short videos.": "Selepas sekolah dia mengikuti sembang kumpulan kelas, sorotan bola sepak dan video pendek.",
    "Video calls with his cousin in [Kuala Belait] are his favourite part.": "Panggilan video dengan sepupunya di [Kuala Belait] ialah bahagian kegemarannya.",
    "At night he does homework with his phone beside him, checking [TikTok] after every question.": "Pada waktu malam dia membuat kerja rumah dengan telefon di sebelahnya, menyemak [TikTok] selepas setiap soalan.",
    "One video autoplays into the next, and at midnight his maths is still unfinished.": "Satu video dimainkan secara automatik ke video seterusnya, dan pada tengah malam kerja matematiknya masih belum siap.",
    "His father walks in.": "Bapanya masuk.",
    "“It’s past your phone time, and your homework is still blank.": "“Masa telefonmu sudah tamat, dan kerja rumahmu masih kosong.",
    "Give me your phone and do your work.”": "Berikan telefonmu dan buat kerjamu.”",
    "Mopi nods, feels lazy, and later sneaks the phone back.": "Mopi mengangguk, berasa malas, dan kemudian mengambil semula telefon itu secara senyap-senyap.",
    "Mopi stands at home with his family.": "Mopi berdiri di rumah bersama keluarganya.",
    "Cards say: phones stay in lockers at school, break-time football with friends.": "Kad menyatakan: telefon disimpan di dalam loker di sekolah, bola sepak bersama kawan-kawan semasa rehat.",
    "Mopi sits on the porch waving at a video call.": "Mopi duduk di beranda sambil melambai dalam panggilan video.",
    "Cards show: the class group chat, football highlights, and a video call with his cousin in Kuala Belait.": "Kad menunjukkan: sembang kumpulan kelas, sorotan bola sepak, dan panggilan video dengan sepupunya di Kuala Belait.",
    "At night, Mopi sits at his desk scrolling his phone while his laptop stays on.": "Pada waktu malam, Mopi duduk di meja sambil menatal telefonnya, manakala komputer ribanya masih terpasang.",
    "Cards say: maths homework unfinished, next video in 3, 12:00 am.": "Kad menyatakan: kerja rumah matematik belum siap, video seterusnya dalam 3, 12.00 malam.",
    "At night, Mopi sits on the sofa with his phone while his father stands behind him.": "Pada waktu malam, Mopi duduk di sofa dengan telefonnya sementara bapanya berdiri di belakangnya.",
    "His father says: It’s past your phone time.": "Bapanya berkata: Masa telefonmu sudah tamat.",
    "Give me your phone and do your work.": "Berikan telefonmu dan buat kerjamu.",
    "Mopi smiles at his laptop, ready to improve things.": "Mopi tersenyum memandang komputer ribanya, bersedia untuk memperbaiki keadaan.",
    "In Mopi’s case, football clips and calls with his cousin make him happy, but late-night videos leave him tired and feeling lazy.": "Bagi Mopi, klip bola sepak dan panggilan dengan sepupunya membuatnya gembira, tetapi video pada lewat malam membuatnya penat dan berasa malas.",
    "In Mopi’s case, his friends and cousin keep him connected, and his father takes the phone instead of talking with him about it.": "Bagi Mopi, kawan-kawan dan sepupunya membuatnya terus berhubung, dan bapanya mengambil telefon itu tanpa berbincang dengannya.",
    "In Mopi’s case, phones stay in lockers at school, so he catches up after school, and at home the phone sits beside his homework.": "Bagi Mopi, telefon disimpan di dalam loker di sekolah, jadi dia mengejar semuanya selepas sekolah, dan di rumah telefon itu berada di sebelah kerja rumahnya.",
    "In Mopi’s case, TikTok plays one video after another, so it’s hard to stop.": "Bagi Mopi, TikTok memainkan satu video demi satu video, jadi sukar untuk berhenti.",
    "In Mopi’s case, there are phone limits at school and at home, but nobody talks about how he uses it, so he sneaks it back instead.": "Bagi Mopi, ada had telefon di sekolah dan di rumah, tetapi tiada sesiapa bercakap tentang cara dia menggunakannya, jadi dia mengambilnya semula secara senyap-senyap.",
    "Video calls with his cousin in Kuala Belait": "Panggilan video dengan sepupunya di Kuala Belait", "Break-time football with friends": "Bola sepak bersama kawan semasa rehat",
    "Class group chat for homework": "Sembang kumpulan kelas untuk kerja rumah", "Autoplay videos at midnight": "Video main automatik pada tengah malam",
    "Maths homework left unfinished": "Kerja rumah matematik tidak siap", "Sneaking the phone back after it’s taken": "Mengambil semula telefon secara senyap-senyap selepas dirampas",
    "e.g. Charge my phone outside my room during homework": "cth. Cas telefonku di luar bilik semasa membuat kerja rumah",
    "📍 Bandar Seri Begawan, Brunei": "📍 Bandar Seri Begawan, Brunei", "Phones stay in lockers at school": "Telefon disimpan di dalam loker di sekolah",
    "Break-time football": "Bola sepak semasa rehat", "Class group chat": "Sembang kumpulan kelas", "Football highlights": "Sorotan bola sepak",
    "Video call with his cousin in Kuala Belait": "Panggilan video dengan sepupunya di Kuala Belait", "Maths homework: unfinished": "Kerja rumah matematik: belum siap",
    "Next video in 3…": "Video seterusnya dalam 3…", "12:00 am": "12.00 malam", "Father": "Bapa",
    "It’s past your phone time. Give me your phone and do your work.": "Masa telefonmu sudah tamat. Berikan telefonmu dan buat kerjamu.",
    "Later: sneaks the phone back": "Kemudian: mengambil semula telefon secara senyap-senyap",
    "Mopi": "Mopi", "Helping Mopi": "Membantu Mopi", "Map Mopi’s ecosystem": "Petakan ekosistem Mopi", "Mopi’s digital life": "Kehidupan digital Mopi",
    "Mopi’s story": "Cerita Mopi", "Mopi’s top 5 values": "5 nilai utama Mopi", "What could Mopi do?": "Apa yang boleh Mopi lakukan?",
    "You’ve helped Mopi.": "Kamu sudah membantu Mopi.", "This one is about you, not Mopi.": "Yang ini tentang dirimu, bukan Mopi.",
    "Just like Mopi, your values are your compass": "Sama seperti Mopi, nilai-nilaimu ialah kompasmu",
    "Pick the five values that matter most to Mopi in his situation": "Pilih lima nilai yang paling penting bagi Mopi dalam situasinya",
    "What would these values look like in Mopi’s next 5 days?": "Bagaimana nilai-nilai ini dalam 5 hari Mopi yang akan datang?",
    "We don’t have any values to plan for Mopi’s week yet.": "Belum ada nilai untuk dirancang bagi minggu Mopi.",
    "Mopi looks at you and says: Okay, my week’s sorted.": "Mopi memandangmu dan berkata: Okey, mingguku sudah tersusun.",
    "You mapped Mopi’s digital life, and planned a week around your own values.": "Kamu telah memetakan kehidupan digital Mopi, dan merancang seminggu berdasarkan nilai-nilaimu sendiri.",
    "Now that you’ve helped Mopi map and understand what makes his digital wellbeing ecosystem, let’s see what he can do to improve it!": "Sekarang kamu sudah membantu Mopi memetakan dan memahami ekosistem kesejahteraan digitalnya, mari kita lihat apa yang boleh dia lakukan untuk memperbaikinya!",
    "Hover over or tap the icons to see what influences our digital wellbeing, including Mopi’s and yours.": "Halakan kursor atau ketik ikon-ikonnya untuk melihat apa yang mempengaruhi kesejahteraan digital kita, termasuk Mopi dan kamu.",
    "Click the star symbol and put it on the circle of a card that shows how technology supports Mopi’s wellbeing.": "Klik simbol bintang, kemudian letakkan pada bulatan di kad yang menunjukkan bagaimana teknologi menyokong kesejahteraan digital Mopi.",
    "Click the exclamation mark symbol and put it on the circle of a card that shows how technology challenges Mopi’s wellbeing.": "Klik simbol tanda seru, kemudian letakkan pada bulatan di kad yang menunjukkan bagaimana teknologi mencabar kesejahteraan digital Mopi.",
    "Being caring to yourself and others helps your digital wellbeing because you think before you comment, and you go easy on yourself when things online go wrong.": "Bersikap prihatin terhadap diri sendiri dan orang lain membantu kesejahteraan digitalmu kerana kamu berfikir dahulu sebelum memberi komen, dan tidak terlalu keras terhadap diri sendiri apabila sesuatu dalam talian tidak kena.",
    "Looking after your feelings and confidence helps your digital wellbeing because you notice which apps and accounts leave you feeling better, and which leave you feeling worse.": "Menjaga perasaan dan keyakinan dirimu membantu kesejahteraan digitalmu kerana kamu sedar aplikasi dan akaun mana yang membuatmu berasa lebih baik, dan mana yang membuatmu berasa lebih buruk.",
    # post-test
    "Mopi, 16, lives in [Bandar Seri Begawan] with his parents and his sister, Aina.": "Mopi, 16 tahun, tinggal di [Bandar Seri Begawan] bersama ibu bapanya dan adik-beradik perempuannya, Aina.",
    "Most nights he plays [online game] with friends from school.": "Hampir setiap malam dia bermain [permainan dalam talian] bersama kawan-kawan dari sekolah.",
    "His parents check Aina’s phone every night and remind her about strangers.": "Ibu bapanya memeriksa telefon Aina setiap malam dan mengingatkannya tentang orang asing.",
    "Nobody ever asks Mopi about his games.": "Tiada sesiapa pernah bertanya kepada Mopi tentang permainannya.",
    "A player offers him rare items for a “small deposit.”": "Seorang pemain menawarkannya item jarang dengan “deposit kecil.”",
    "Mopi pays with his savings.": "Mopi membayar dengan wang simpanannya.",
    "The items never come, and the player blocks him.": "Item itu tidak pernah sampai, dan pemain itu menyekatnya.",
    "He stays up late, angry and embarrassed, and tells no one.": "Dia berjaga hingga lewat malam, marah dan malu, dan tidak memberitahu sesiapa.",
    "“If I say something, they’ll just ban the game,” he thinks.": "“Kalau aku beritahu, mereka akan terus mengharamkan permainan itu,” fikirnya.",
    "Mopi sits on his bed playing a game on his phone, smiling.": "Mopi duduk di atas katil bermain permainan di telefonnya sambil tersenyum.",
    "Squad chat: Faiz: Online tonight?": "Sembang skuad: Faiz: Online malam ini?",
    "Aiman: Let’s finish the raid!": "Aiman: Jom habiskan raid!", "Mopi: On my way!": "Mopi: Aku datang!",
    "The family at home.": "Keluarga itu di rumah.",
    "His mother checks Aina’s phone and says: Be careful with strangers, Aina.": "Ibunya memeriksa telefon Aina dan berkata: Hati-hati dengan orang asing, Aina.",
    "A card says nobody asks about Mopi’s games.": "Satu kad menyatakan tiada sesiapa bertanya tentang permainan Mopi.",
    "Close-up of Mopi looking shocked at his phone.": "Gambar dekat Mopi memandang telefonnya dengan terkejut.",
    "A player offers rare items for a small deposit.": "Seorang pemain menawarkan item jarang dengan deposit kecil.",
    "Then: Paid with savings.": "Kemudian: Dibayar dengan wang simpanan.", "The player blocked you.": "Pemain itu telah menyekatmu.",
    "Mopi sits in a dark room late at night, phone in hand.": "Mopi duduk di dalam bilik yang gelap pada lewat malam, telefon di tangan.",
    "He thinks: If I say something, they’ll just ban the game.": "Dia berfikir: Kalau aku beritahu, mereka akan terus mengharamkan permainan itu.",
    "What best explains what’s happening to Mopi?": "Apakah yang paling tepat menerangkan apa yang berlaku kepada Mopi?",
    "It’s only a game, so losing some savings online doesn’t really matter much.": "Itu cuma permainan, jadi kehilangan sedikit wang simpanan dalam talian tidaklah penting.",
    "Online games are the real problem, so Mopi’s parents should ban them now.": "Permainan dalam talian ialah masalah sebenar, jadi ibu bapa Mopi patut mengharamkannya sekarang.",
    "Friends and games help, but the scam hurts and silence makes it worse.": "Kawan dan permainan membantu, tetapi penipuan itu menyakitkan dan berdiam diri memburukkan keadaan.",
    "Mopi lost his savings and his sleep, and he’s carrying it alone.": "Mopi kehilangan wang simpanan dan waktu tidurnya, dan dia menanggungnya seorang diri.",
    "Look again: would a ban fix it?": "Lihat semula: adakah larangan akan menyelesaikannya?",
    "You spotted that something is hurting Mopi.": "Kamu perasan ada sesuatu yang menyakiti Mopi.",
    "But gaming is also time with his friends, and a ban would make him even less likely to tell anyone next time.": "Tetapi bermain permainan juga masa bersama kawan-kawannya, dan larangan akan membuatnya lebih enggan memberitahu sesiapa pada masa akan datang.",
    "His friends support Mopi, while the scam and staying silent are making things worse.": "Kawan-kawannya menyokong Mopi, manakala penipuan itu dan sikap berdiam diri memburukkan keadaan.",
    "Go back to the course to look at Mopi’s story again, then try once more.": "Kembali ke kursus untuk melihat cerita Mopi sekali lagi, kemudian cuba sekali lagi.",
    "Squad chat": "Sembang skuad", "Faiz": "Faiz", "Online tonight?": "Online malam ini?", "Aiman": "Aiman", "Let’s finish the raid!": "Jom habiskan raid!",
    "On my way!": "Aku datang!", "Mother": "Ibu", "Be careful with strangers, Aina.": "Hati-hati dengan orang asing, Aina.",
    "Nobody asks about Mopi’s games": "Tiada sesiapa bertanya tentang permainan Mopi", "Player": "Pemain",
    "Rare items for a “small deposit” 👉": "Item jarang dengan “deposit kecil” 👉", "Paid with savings": "Dibayar dengan wang simpanan",
    "The player blocked you": "Pemain itu telah menyekatmu", "“If I say something, they’ll just ban the game.”": "“Kalau aku beritahu, mereka akan terus mengharamkan permainan itu.”",
    "1:30 am · angry and embarrassed": "1.30 pagi · marah dan malu",
    "no diamonds this time, but you’ve learned something new": "tiada berlian kali ini, tetapi kamu telah belajar sesuatu yang baharu",
    "Total diamonds:": "Jumlah berlian:", "classmate": "Rakan sekelas", "stranger": "orang asing",
}
