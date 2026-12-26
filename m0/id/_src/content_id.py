"""Indonesia (m0/id) content: stories, knowledge question, feedback and the lesson activities built on the story.
Source: contextualized story table (Indonesia row). Lesson activity wording (rings notes, mark cards, plan example) is
an ID adaptation of the Indonesian story; it needs review by the ID lead and researcher.
[Brackets] mark names country teams may change; they show without brackets on screen."""

PRE_STORY = [
    "Tilo, 14, lives in [Medan] with Mama and her little brother. She loves drawing and shares short videos of her sketches online. Her friends always cheer her on.",
    "One day a classmate comments under her video: “when are you gonna glow up? 😂” Tilo looks up what “glow up” means and suddenly understands.",
    "She deletes the video and stops posting. Now she wears her biggest hoodie to school every day and spends break time alone in the library.",
    "In the kitchen, Mama notices Tilo isn’t talking and asks what’s wrong. Tilo says, “Nothing.” She’s afraid Mama will scold her or take her phone.",
]
PRE_ALT = [
    "Tilo sits at her desk at home, drawing in a sketchbook while filming it on her phone. Her video post My sketch has 56 likes. Comments: Nadia: So good! Draw me next! Bima: Keep posting!",
    "Close-up of Tilo looking hurt at her phone. A comment from a classmate: when are you gonna glow up? A search bar: what does glow up mean.",
    "Tilo sits alone in the school library in a big hoodie, holding a book. A message says Video deleted. Posts: 0.",
    "Tilo and Mama in the kitchen. Mama asks: What’s wrong? Tilo answers: Nothing.",
]
PRE_K = {
    "question": "What best explains what’s happening to Tilo?",
    "options": [
        "It was only a joke, so Tilo just needs to stop taking comments to heart.",
        "Posting online is the real problem, so Tilo should stop sharing her art.",
        "Friends and art help, but the comment hurts and hiding it makes it worse.",
    ],
    "feedback": [
        ("Not quite", "A joke can still hurt.",
         "The comment changed how Tilo sees herself. She stopped posting, hides in her hoodie and sits alone at break. That’s a sign something is wrong, not that she’s too sensitive."),
        ("Almost", "Look again: is posting the whole story?",
         "You spotted that the comment hurt Tilo. But sharing her drawings is also where her friends cheer her on. Stopping would take that away, and she’d still have no one to talk to."),
        ("That’s right!", "You saw how the pieces fit together.",
         "Good thinking. Her art and her friends support Tilo, while the comment and staying quiet are wearing her down. Seeing this clearly is the first step to digital thriving."),
    ],
}

LESSON_STORY = [
    "Mopi, 15, lives with Ibu, his big sister Sari and Nenek in a village near [Garut]. Ayah works in [Jakarta]. The family shares one phone with prepaid data.",
    "The phone helps a lot. Every Sunday Mopi video-calls Ayah. He learns motorbike repair from tutorials and plans activities with his mosque youth group.",
    "But at night, short videos play one after another. Mopi keeps the phone past his turn, and the data runs out before Sari can finish her homework.",
    "On Sunday there’s no data left for Ayah’s call. Sari is angry, Ibu doesn’t know how to change the settings, and Mopi feels guilty but says nothing.",
]
LESSON_ALT = [
    "Mopi stands with Ibu, his big sister Sari and Nenek in front of their village house. Ibu holds the family’s one phone. A card says: one family phone, prepaid data. Ayah works in Jakarta.",
    "Mopi sits on the porch with the family phone. Cards show: Sunday video call with Ayah, a motorbike repair tutorial, and the mosque youth group chat planning an activity.",
    "Mopi lies awake at night watching short videos on the family phone. A card says Next video in 3, and the data meter shows 5% left.",
    "The family in the living room on Sunday. Sari looks angry, Ibu holds the phone, and Mopi looks down. The phone shows: No data left. Ayah’s call can’t connect.",
]
LESSON_BRIDGE_ALT = "Mopi smiles, holding the family phone, ready to improve things."
RINGS_MOPI = {
    "me": "In Mopi’s case, learning and calling Ayah make him happy, but late-night videos leave him tired and guilty.",
    "people": "In Mopi’s case, Ayah and his mosque youth group keep him connected, Sari needs the phone too, and Ibu could help if she knew how.",
    "places": "In Mopi’s case, he lives in a village where the whole family shares one phone and one data plan.",
    "platforms": "In Mopi’s case, short videos play one after another, so it’s hard to stop.",
    "rules": "In Mopi’s case, there’s no family agreement on phone turns or data, and he stays quiet instead of asking for one.",
}
MARK_CARDS = [
    ("Sunday video call with Ayah", "star"), ("Motorbike repair tutorials", "star"), ("Planning with his mosque youth group", "star"),
    ("Short videos playing late at night", "bang"), ("Data runs out before Sari’s homework", "bang"), ("Feeling guilty but saying nothing", "bang"),
]
PLAN_MOPI_PH = "e.g. Agree on phone turns with Sari and Ibu"

POST_STORY = [
    "Mopi, 15, lives in [Surabaya]. Every evening he plays [online game] with his squad, Raka and Dimas. They joke, plan matches and help each other with homework.",
    "A stranger in the game offers cheap diamonds through a link. Mopi pays with his pocket-money savings. The diamonds never arrive, and his account is stolen.",
    "He stays up late trying to get his account back. Nobody at home ever asks about his gaming, so nobody notices.",
    "“It’s only a game,” he tells himself. He doesn’t report it or tell anyone, and now the stolen account is sending the same link to his friends.",
]
POST_ALT = [
    "Mopi sits on his bed playing a game on his phone, smiling. Squad chat: Raka: Push tonight? Dimas: Help me with maths after! Mopi: Let’s go!",
    "Close-up of Mopi looking shocked at his phone. In-game chat from a stranger: Cheap diamonds! 70% off, with a link. Then: Paid with savings. Login failed: account taken.",
    "Mopi sits in a dark room late at night, tired, phone in hand. A card says 1:20 am, trying to get the account back.",
    "Mopi sits on a beanbag, thinking, phone in hand. Thought bubble: It’s only a game. A card shows Raka and Dimas received the same link from Mopi’s account.",
]
POST_K = {
    "question": "What best explains what’s happening to Mopi?",
    "options": [
        "It’s only a game, so losing an account online doesn’t really matter much.",
        "Online games are the real problem, so Mopi should just quit playing them.",
        "His squad helps, but the scam hurts and keeping it secret makes it worse.",
    ],
    "feedback": [
        ("Not quite", "A game can still cause real harm.",
         "What happened online has cost Mopi his savings and his sleep, and now it’s reaching his friends too. Online and offline life are connected."),
        ("Almost", "Look again: is gaming the whole story?",
         "You spotted that something is hurting Mopi. But gaming is also where his friendships are. Quitting wouldn’t get his money back, and he still wouldn’t have anyone to tell."),
        ("That’s right!", "You saw how the pieces fit together.",
         "Good thinking. Mopi’s squad supports him, while the scam, the lost sleep and staying silent are making things worse. Seeing this clearly is the first step to digital thriving."),
    ],
}

# Overlays: small animated cards on the story pictures (aria-hidden; the picture alt text carries the same words).
# Shared helper IDC(ov, x, y, w, delay, items) draws a white card; items: {av|icon, who, msg, bg, fg, big}.
IDC = r'''const IDC = (ov, x, y, w, d, items) => { const c = D(el("div", "ov", `left:${x}px;top:${y}px;width:${w}px;background:#fff;border-radius:32px;box-shadow:0 12px 30px rgba(0,0,0,.15);padding:24px 28px;display:flex;flex-direction:column;gap:14px;box-sizing:border-box`), d); ov.appendChild(c);
    items.forEach((it, k) => { const r = D(el("div", null, "display:flex;align-items:center;gap:16px"), d + .5 + k * .6);
      if (it.av) { const a = el("img", null, "width:72px;height:72px;border-radius:50%;flex:none;object-fit:cover"); a.src = IMG[it.av]; a.alt = ""; r.appendChild(a); }
      if (it.icon) r.appendChild(txt("div", null, "font-size:44px;flex:none;width:72px;text-align:center", it.icon));
      const t = el("div", null, "display:flex;flex-direction:column;align-items:flex-start;gap:6px;min-width:0");
      if (it.who) t.appendChild(txt("div", null, "font-size:22px;font-weight:800;color:var(--g3)", it.who));
      if (it.msg) t.appendChild(txt("div", null, `font-size:26px;font-weight:${it.big ? 800 : 600};line-height:1.3;padding:10px 20px;border-radius:22px;background:${it.bg || "#ECFAF7"};color:${it.fg || "#212121"}`, it.msg));
      r.appendChild(t); c.appendChild(r); }); return c; };
  const IDT = (ov, x, y, w, d, text) => ov.appendChild(D(txt("div", "ov thought", `left:${x}px;top:${y}px;width:${w}px;height:150px;padding:0 50px;box-sizing:border-box`, text), d));
'''
PRE_OV = r'''[
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "✏️", who: "Tilo", msg: "My sketch", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { icon: "♥", msg: "56", bg: "#FFEBEE", fg: "#E53935", big: 1 },
                                      { av: "av_fah", who: "Nadia", msg: "So good! Draw me next!" }, { av: "av_bank", who: "Bima", msg: "Keep posting!" }]),
    ov => { IDC(ov, 1240, 60, 620, .2, [{ icon: "💬", who: "[classmate]", msg: "when are you gonna glow up? 😂", bg: "#E3F7FD" }]);
            IDC(ov, 1240, 330, 620, 2.2, [{ icon: "🔍", msg: "what does “glow up” mean", bg: "#F4F4F4" }]); },
    ov => IDC(ov, 1240, 60, 620, .3, [{ icon: "🗑", msg: "Video deleted", big: 1, bg: "#F4F4F4" }, { icon: "📭", msg: "Posts: 0", bg: "#F4F4F4" }]),
    ov => { IDC(ov, 1240, 60, 620, .3, [{ icon: "👩", who: "Mama", msg: "What’s wrong?", bg: "#F0E5F4" }]);
            IDC(ov, 1240, 290, 620, 1.6, [{ av: "av_tilo", who: "Tilo", msg: "Nothing.", bg: "#E3F7FD" }]); }
  ]'''
LESSON_OV = r'''[
    ov => { ov.appendChild(D(txt("div", "tagname", "left:430px;top:60px", "📍 Garut, Indonesia"), .1));
            IDC(ov, 1260, 60, 600, .4, [{ icon: "📱", msg: "1 family phone", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { icon: "📶", msg: "Prepaid data", bg: "#E3F7FD" }, { icon: "👨", msg: "Ayah works in [Jakarta]", bg: "#ECFAF7" }]); },
    ov => IDC(ov, 1260, 60, 600, .2, [{ icon: "📹", msg: "Sunday video call with Ayah" }, { icon: "🔧", msg: "Motorbike repair tutorial" }, { icon: "🕌", msg: "Mosque youth group chat", bg: "#F0E5F4" }]),
    ov => IDC(ov, 1260, 60, 600, .3, [{ icon: "▶", msg: "Next video in 3…", bg: "#F4F4F4" }, { icon: "📶", msg: "Data left: 5%", bg: "#FFEBEE", fg: "#C62828", big: 1 }]),
    ov => IDC(ov, 1260, 60, 600, .3, [{ icon: "📵", msg: "No data left", big: 1, bg: "#FFEBEE", fg: "#C62828" }, { icon: "📞", msg: "Ayah’s call can’t connect", bg: "#F4F4F4" }]),
    () => {}
  ]'''
POST_OV = r'''[
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "🎮", msg: "Squad chat", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { av: "av_shone", who: "Raka", msg: "Push tonight?" },
                                      { av: "av_bank2", who: "Dimas", msg: "Help me with maths after!" }, { av: "mopi", who: "Mopi", msg: "Let’s go!", bg: "#E3F7FD" }]),
    ov => { IDC(ov, 1240, 60, 620, .2, [{ icon: "👤", who: "[stranger]", msg: "Cheap diamonds! 70% off 👉 link", bg: "#E3F7FD" }, { icon: "💸", msg: "Paid with savings", bg: "#F4F4F4" }]);
            IDC(ov, 1240, 420, 620, 2.6, [{ icon: "⚠️", msg: "Login failed: account taken", big: 1, bg: "#FFEBEE", fg: "#C62828" }]); },
    ov => IDC(ov, 1240, 60, 620, .3, [{ icon: "🕐", msg: "1:20 am", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { icon: "🔄", msg: "Trying to get the account back…", bg: "#F4F4F4" }]),
    ov => { IDT(ov, 1180, 60, 700, .4, "“It’s only a game.”");
            IDC(ov, 1240, 290, 620, 1.8, [{ av: "av_shone", who: "Raka", msg: "Cheap diamonds! 👉 link", bg: "#FFEBEE" }, { av: "av_bank2", who: "Dimas", msg: "Cheap diamonds! 👉 link", bg: "#FFEBEE" }]); }
  ]'''


# revision 1 (ID draft from the agreed story; needs review by the ID lead and the Indonesia country team)
WEB_NOTES = {
    "school": "Sari needs the phone to finish her homework.",
    "people": "He video-calls Ayah every Sunday and plans activities with his mosque youth group.",
    "rules": "There’s no family agreement on phone turns or data, and Mopi stays quiet instead of asking for one.",
    "phone": "Tutorials teach him motorbike repair, but short videos play one after another at night.",
    "home": "In the village, the whole family shares one phone and one data plan.",
}
VALS_THOUGHTS = ["“I feel happy when I call Ayah.”", "“I feel guilty when the data runs out.”"]
REV_ID = dict(zip(list(WEB_NOTES.values()) + VALS_THOUGHTS, [
    "Sari butuh HP untuk menyelesaikan PR-nya.",
    "Dia video call dengan Ayah setiap Minggu dan merencanakan kegiatan bersama remaja masjid.",
    "Tidak ada kesepakatan keluarga soal giliran HP atau kuota, dan Mopi diam saja alih-alih memintanya.",
    "Tutorial mengajarinya memperbaiki motor, tapi video pendek terus berputar satu demi satu di malam hari.",
    "Di desa, seluruh keluarga berbagi satu HP dan satu paket data.",
    "“Aku senang saat menelepon Ayah.”",
    "“Aku merasa bersalah saat kuotanya habis.”"]))
