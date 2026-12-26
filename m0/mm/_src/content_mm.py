"""Myanmar (m0/mm) content: stories, knowledge question, feedback and the lesson activities built on the story.
Source: agreed contextualized story table (Myanmar row). Story, question and feedback text are verbatim from the table.
Lesson activity wording (rings notes, mark cards, plan example), the overlay cards and the names Su Su, Ko Aung, Kyaw and Htet are an ID
adaptation of the Myanmar story; they need review by the ID lead and the Myanmar country team.
Safeguarding: the pre-test story is a threat to share an edited photo (sextortion pattern). The story names no helpline; the Myanmar team
must add a localised help and referral note before release. Pictures reuse existing scenes and studio renders (scenes.py).
Burmese (Unicode) translations by Claude; native review needed. Text uses a bundled subset of Noto Sans Myanmar."""

PRE_STORY = [
    "Tilo, 15, lives in [Yangon] with her parents. She shares her handwritten study notes on a small online page, and classmates thank her before every exam.",
    "Then an unknown account starts commenting on her body under every post. It messages her: “I’ll share an edited photo of you with your class.”",
    "Tilo stops posting, can’t focus in class, and checks her phone all night in case the photo appears.",
    "Her mother asks why she seems so jumpy. “Exam stress,” Tilo says. She’s afraid her parents will ban her from the internet.",
]
PRE_ALT = [
    "Tilo sits at her desk holding a page of handwritten notes. Cards show: her study notes page, and her classmate Su Su commenting: Thank you! Your notes saved me.",
    "Close-up of Tilo looking scared at her phone. A card shows a message from an unknown account: I’ll share an edited photo of you with your class.",
    "Tilo sits on her bed in a dark room at night with her phone. Cards say: posts stopped, and 2:30 am, checking again.",
    "Tilo and her mother in the kitchen. Her mother asks: Why are you so jumpy? Tilo says: Exam stress.",
]
PRE_IMG = {"s1": "pre_s1.png", "s2": "pre_s2.png", "s3": "m0/br/_src/scenes/pre_s3.png", "s4": "m0/id/pretest/img/s4.webp"}
PRE_K = {
    "question": "What best explains what’s happening to Tilo?",
    "options": [
        "Online comments aren’t real life, so Tilo should just ignore that account.",
        "Her notes page is the real problem, so Tilo should delete it right away now.",
        "Her page helps others, but the account threatens her and hiding it is risky.",
    ],
    "feedback": [
        ("Not quite", "Online threats are real.",
         "Tilo can’t focus or sleep, and the account is threatening to share a photo of her. This is serious, and it’s exactly the kind of thing a trusted adult can help with."),
        ("Almost", "Look again: is the page the whole story?",
         "You spotted that something is hurting Tilo. But her notes page helps her classmates and is something she’s proud of. Deleting it wouldn’t stop the threat."),
        ("That’s right!", "You saw how the pieces fit together.",
         "Good thinking. Her notes page is a real strength, while the threats and staying quiet put Tilo at risk. Seeing this clearly is the first step to getting help."),
    ],
}

LESSON_STORY = [
    "Mopi, 15, lives in [Mandalay] with his mother, grandmother and older brother. He learns guitar from online videos and plays for his grandmother in the evenings.",
    "His class group chat is busy with homework, jokes and plans. Messages keep coming until late, and Mopi feels he has to reply to every one.",
    "He keeps the phone on his pillow so he won’t miss anything. He wakes at every buzz and falls asleep in morning class.",
    "His teacher takes his phone for the day. At home his brother laughs, “Just mute the group.” Mopi worries his friends will think he’s ignoring them.",
]
LESSON_ALT = [
    "Mopi plays guitar in the living room. Cards show: 📍 Mandalay, Myanmar, a guitar lesson video, and Grandma saying: Play one more!",
    "Mopi smiles at his phone. Cards show the class group chat: homework, jokes and plans, and 63 new messages.",
    "Mopi lies on his bed at night with his phone. Cards say: phone on the pillow, every buzz wakes him, and asleep in morning class.",
    "Mopi stands holding his phone, worried. Cards say: Phone taken for the day, and his brother Ko Aung laughing: Just mute the group. Mopi thinks: Will they think I’m ignoring them?",
]
LESSON_IMG = {"st1": "m0/th/posttest/img/s1.webp", "st2": "lesson_st2.png", "st3": "lesson_st3.png", "st4": "lesson_st4.png", "st5": "m0/th/lesson/img/st5.webp"}
RINGS_MOPI = {
    "me": "In Mopi’s case, he loves learning guitar, but feeling he must answer every message costs him his sleep.",
    "people": "In Mopi’s case, he plays for his grandmother, his classmates message late, his teacher takes his phone, and his brother laughs.",
    "places": "In Mopi’s case, his phone sits on his pillow, so his bed is where the messages reach him all night.",
    "platforms": "In Mopi’s case, online videos teach him guitar, while the class group chat keeps buzzing until late.",
    "rules": "In Mopi’s case, the school takes his phone for a day, but no one has agreed when the class chat goes quiet at night.",
}
MARK_CARDS = [
    ("Guitar lessons from online videos", "star"), ("Playing for his grandmother", "star"), ("Homework help in the class chat", "star"),
    ("Replying to every message until late", "bang"), ("Phone on his pillow all night", "bang"), ("Falling asleep in morning class", "bang"),
]
PLAN_MOPI_PH = "e.g. Mute the class chat after 9 pm and tell my friends why"

POST_STORY = [
    "Mopi, 16, lives in [Bago] and plays for his school football team. He posts match photos online, and his teammates cheer him on in the comments.",
    "Someone makes a fake account with his name and photo, and uses it to send rude messages to his classmates.",
    "His classmates stop talking to him. He can’t sleep and keeps checking what the fake account will post next.",
    "His father notices he skipped training. “Just tired,” Mopi says. He fears his father will blame him for posting photos at all.",
]
POST_ALT = [
    "Mopi stands on the football field with his phone. Cards show: a match photo posted, and teammates Kyaw and Htet commenting: What a goal! Captain!",
    "Close-up of Mopi looking shocked at his phone. Cards show: a fake account with his name and photo, sending rude messages to classmates.",
    "Mopi sits in a dark room late at night with his phone. Cards say: classmates not talking to him, and 1:50 am, checking the fake account again.",
    "At night, Mopi sits on the sofa while his father stands behind him. His father asks: You skipped training? Mopi says: Just tired.",
]
POST_IMG = {"s1": "post_s1.png", "s2": "m0/id/posttest/img/s2.webp", "s3": "m0/id/posttest/img/s3.webp", "s4": "m0/br/_src/scenes/lesson_st4.png"}
POST_K = {
    "question": "What best explains what’s happening to Mopi?",
    "options": [
        "It’s only an online account, so Mopi should ignore it and move on quickly.",
        "Posting photos is the real problem, so Mopi should never post online again.",
        "His team supports him, but the fake account hurts and hiding it is risky.",
    ],
    "feedback": [
        ("Not quite", "An online account can still cause real harm.",
         "The fake account has cost Mopi his friends’ trust, his sleep and his training. Online and offline life are connected."),
        ("Almost", "Look again: is posting the whole story?",
         "You spotted that something is hurting Mopi. But sharing match photos is also how he connects with his team. The problem is the person behind the fake account, not Mopi."),
        ("That’s right!", "You saw how the pieces fit together.",
         "Good thinking. His team supports Mopi, while the fake account and staying quiet are making things worse. Seeing this clearly is the first step to digital thriving."),
    ],
}

PRE_OV = r'''[
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "📒", msg: "Tilo’s study notes", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { av: "av_fah", who: "Su Su", msg: "Thank you! Your notes saved me 🙏" }]),
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "👤", who: "Unknown account", msg: "I’ll share an edited photo of you with your class.", big: 1, bg: "#FFEBEE", fg: "#C62828" }]),
    ov => IDC(ov, 1240, 60, 620, .3, [{ icon: "⏸", msg: "Posts stopped", bg: "#F4F4F4" }, { icon: "🕑", msg: "2:30 am · checking again", big: 1, bg: "#F0E5F4", fg: "var(--P)" }]),
    ov => { IDC(ov, 1240, 60, 620, .3, [{ icon: "👩", who: "Mother", msg: "Why are you so jumpy?", bg: "#F0E5F4" }]);
            IDC(ov, 1240, 290, 620, 1.6, [{ av: "av_tilo", who: "Tilo", msg: "Exam stress.", bg: "#E3F7FD" }]); }
  ]'''
LESSON_OV = r'''[
    ov => { ov.appendChild(D(txt("div", "tagname", "left:430px;top:60px", "📍 Mandalay, Myanmar"), .1));
            IDC(ov, 1260, 60, 600, .4, [{ icon: "▶", msg: "Guitar lesson video", bg: "#ECFAF7" }, { icon: "👵", who: "Grandma", msg: "Play one more!", bg: "#F0E5F4" }]); },
    ov => IDC(ov, 1260, 60, 600, .2, [{ icon: "💬", who: "Class group chat", msg: "Homework · jokes · plans", bg: "#F4F4F4" }, { icon: "🔔", msg: "63 new messages", big: 1, bg: "#FFEBEE", fg: "#C62828" }]),
    ov => IDC(ov, 1260, 60, 600, .3, [{ icon: "🛏", msg: "Phone on the pillow", bg: "#F4F4F4" }, { icon: "📳", msg: "Every buzz wakes him", bg: "#F0E5F4" }, { icon: "😴", msg: "Asleep in morning class", big: 1, bg: "#FFEBEE", fg: "#C62828" }]),
    ov => { IDC(ov, 1260, 60, 600, .3, [{ icon: "📵", msg: "Phone taken for the day", bg: "#F4F4F4" }, { icon: "😆", who: "Ko Aung", msg: "Just mute the group.", bg: "#F0E5F4" }]);
            IDT(ov, 1200, 400, 660, 1.6, "“Will they think I’m ignoring them?”"); },
    () => {}
  ]'''
POST_OV = r'''[
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "⚽", msg: "Match photo posted", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { av: "av_shone", who: "Kyaw", msg: "What a goal! ⚽" },
                                      { av: "av_bank2", who: "Htet", msg: "Captain! 🙌" }]),
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "👤", who: "Fake account: Mopi", msg: "Rude messages sent to classmates", big: 1, bg: "#FFEBEE", fg: "#C62828" }]),
    ov => IDC(ov, 1240, 60, 620, .3, [{ icon: "🙅", msg: "Classmates not talking to him", bg: "#F4F4F4" }, { icon: "🕑", msg: "1:50 am · checking again", big: 1, bg: "#F0E5F4", fg: "var(--P)" }]),
    ov => { IDC(ov, 1240, 60, 620, .3, [{ icon: "👨", who: "Father", msg: "You skipped training?", bg: "#F0E5F4" }]);
            IDC(ov, 1240, 290, 620, 1.6, [{ av: "mopi", who: "Mopi", msg: "Just tired.", bg: "#E3F7FD" }]); }
  ]'''

COUNTRY = "Myanmar"
COUNTRY_L = {"my": "မြန်မာ"}
MY = {
    "Tilo, 15, lives in [Yangon] with her parents.": "Tilo (၁၅ နှစ်) က [ရန်ကုန်] မှာ မိဘတွေနဲ့ နေတယ်။",
    "She shares her handwritten study notes on a small online page, and classmates thank her before every exam.": "သူ့လက်ရေးမူ စာကျက်မှတ်စုတွေကို အွန်လိုင်းစာမျက်နှာလေးမှာ မျှဝေပြီး စာမေးပွဲတိုင်းမတိုင်ခင် အတန်းဖော်တွေက ကျေးဇူးတင်ကြတယ်။",
    "Then an unknown account starts commenting on her body under every post.": "အဲဒီနောက် မသိတဲ့ အကောင့်တစ်ခုက ပို့စ်တိုင်းအောက်မှာ သူ့ခန္ဓာကိုယ်အကြောင်း မှတ်ချက်ပေးလာတယ်။",
    "It messages her: “I’ll share an edited photo of you with your class.”": "ပြီးတော့ “မင်းရဲ့ ပြင်ထားတဲ့ ဓာတ်ပုံကို မင်းအတန်းကို မျှဝေမယ်” လို့ မက်ဆေ့ချ်ပို့တယ်။",
    "Tilo stops posting, can’t focus in class, and checks her phone all night in case the photo appears.": "Tilo ပို့စ်တင်တာ ရပ်လိုက်တယ်၊ အတန်းထဲမှာ အာရုံမစူးစိုက်နိုင်တော့ဘူး၊ ဓာတ်ပုံ ပေါ်လာမလားဆိုပြီး တစ်ညလုံး ဖုန်းကို စစ်နေတယ်။",
    "Her mother asks why she seems so jumpy.": "သူ့အမေက ဘာလို့ ဒီလောက် လန့်လန့်ဖြန့်ဖြန့် ဖြစ်နေလဲ မေးတယ်။",
    "“Exam stress,” Tilo says.": "“စာမေးပွဲ စိတ်ဖိစီးလို့ပါ” လို့ Tilo ပြောတယ်။",
    "She’s afraid her parents will ban her from the internet.": "မိဘတွေက အင်တာနက်သုံးခွင့် ပိတ်မှာကို သူ ကြောက်နေတယ်။",
    "Tilo sits at her desk holding a page of handwritten notes.": "Tilo က လက်ရေးမှတ်စုစာရွက်ကို ကိုင်ပြီး စားပွဲမှာ ထိုင်နေတယ်။",
    "Cards show: her study notes page, and her classmate Su Su commenting: Thank you!": "ကတ်တွေမှာ- သူ့စာကျက်မှတ်စုစာမျက်နှာနဲ့ အတန်းဖော် Su Su ရဲ့ မှတ်ချက်- ကျေးဇူးပါ!",
    "Your notes saved me.": "နင့်မှတ်စုတွေကြောင့် ငါ အဆင်ပြေသွားတယ်။",
    "Close-up of Tilo looking scared at her phone.": "Tilo က ဖုန်းကို ကြောက်ရွံ့စွာ ကြည့်နေတဲ့ အနီးကပ်ပုံ။",
    "A card shows a message from an unknown account: I’ll share an edited photo of you with your class.": "ကတ်တစ်ခုမှာ မသိတဲ့ အကောင့်က မက်ဆေ့ချ်- မင်းရဲ့ ပြင်ထားတဲ့ ဓာတ်ပုံကို မင်းအတန်းကို မျှဝေမယ်။",
    "Tilo sits on her bed in a dark room at night with her phone.": "ညဘက် အမှောင်ခန်းထဲက ကုတင်ပေါ်မှာ Tilo ဖုန်းကိုင်ပြီး ထိုင်နေတယ်။",
    "Cards say: posts stopped, and 2:30 am, checking again.": "ကတ်တွေမှာ- ပို့စ်တင်တာ ရပ်ထား၊ နံနက် ၂:၃၀၊ ထပ်စစ်နေ။",
    "Tilo and her mother in the kitchen.": "မီးဖိုချောင်ထဲမှာ Tilo နဲ့ သူ့အမေ။",
    "Her mother asks: Why are you so jumpy?": "အမေက မေးတယ်- ဘာလို့ ဒီလောက် လန့်လန့်ဖြန့်ဖြန့် ဖြစ်နေတာလဲ?",
    "Tilo says: Exam stress.": "Tilo ပြောတယ်- စာမေးပွဲ စိတ်ဖိစီးလို့ပါ။",
    "What best explains what’s happening to Tilo?": "Tilo မှာ ဖြစ်နေတာကို ဘယ်အဖြေက အကောင်းဆုံး ရှင်းပြလဲ?",
    "Online comments aren’t real life, so Tilo should just ignore that account.": "အွန်လိုင်းမှတ်ချက်တွေက တကယ့်ဘဝ မဟုတ်လို့ Tilo က အဲဒီအကောင့်ကို လျစ်လျူရှုရုံပဲ။",
    "Her notes page is the real problem, so Tilo should delete it right away now.": "မှတ်စုစာမျက်နှာက တကယ့်ပြဿနာမို့ Tilo က အခုချက်ချင်း ဖျက်ပစ်သင့်တယ်။",
    "Her page helps others, but the account threatens her and hiding it is risky.": "သူ့စာမျက်နှာက တခြားသူကို ကူညီပေမယ့် အကောင့်က ခြိမ်းခြောက်ပြီး ဖုံးထားတာ အန္တရာယ်ရှိတယ်။",
    "Online threats are real.": "အွန်လိုင်းခြိမ်းခြောက်မှုတွေက တကယ်ပါ။",
    "Tilo can’t focus or sleep, and the account is threatening to share a photo of her.": "Tilo အာရုံမစူးစိုက်နိုင်၊ မအိပ်နိုင်ဖြစ်နေပြီး အကောင့်က သူ့ဓာတ်ပုံကို မျှဝေမယ်လို့ ခြိမ်းခြောက်နေတယ်။",
    "This is serious, and it’s exactly the kind of thing a trusted adult can help with.": "ဒါက အရေးကြီးပြီး ယုံကြည်ရတဲ့ လူကြီးတစ်ယောက်က ကူညီပေးနိုင်တဲ့ ကိစ္စမျိုးပါပဲ။",
    "Look again: is the page the whole story?": "ပြန်ကြည့်ပါ- စာမျက်နှာက ဇာတ်လမ်းတစ်ခုလုံးလား?",
    "You spotted that something is hurting Tilo.": "Tilo ကို တစ်ခုခုက ထိခိုက်နေတာကို သင် သတိထားမိပါတယ်။",
    "But her notes page helps her classmates and is something she’s proud of.": "ဒါပေမဲ့ သူ့မှတ်စုစာမျက်နှာက အတန်းဖော်တွေကို ကူညီပြီး သူ ဂုဏ်ယူတဲ့ အရာပါ။",
    "Deleting it wouldn’t stop the threat.": "ဖျက်လိုက်ရုံနဲ့ ခြိမ်းခြောက်မှုက မရပ်ပါဘူး။",
    "Her notes page is a real strength, while the threats and staying quiet put Tilo at risk.": "သူ့မှတ်စုစာမျက်နှာက တကယ့်အားသာချက်ဖြစ်ပြီး ခြိမ်းခြောက်မှုနဲ့ နှုတ်ဆိတ်နေတာက Tilo ကို အန္တရာယ်ဖြစ်စေတယ်။",
    "Seeing this clearly is the first step to getting help.": "ဒါကို ရှင်းရှင်းလင်းလင်း မြင်တာက အကူအညီရဖို့ ပထမခြေလှမ်းပါ။",
    "Mopi, 15, lives in [Mandalay] with his mother, grandmother and older brother.": "Mopi (၁၅ နှစ်) က [မန္တလေး] မှာ အမေ၊ အဖွားနဲ့ အစ်ကိုတို့နဲ့ နေတယ်။",
    "He learns guitar from online videos and plays for his grandmother in the evenings.": "အွန်လိုင်းဗီဒီယိုတွေကနေ ဂစ်တာ သင်ပြီး ညနေတိုင်း အဖွားအတွက် တီးပြတယ်။",
    "His class group chat is busy with homework, jokes and plans.": "သူ့အတန်းရဲ့ group chat မှာ အိမ်စာ၊ ဟာသနဲ့ အစီအစဉ်တွေနဲ့ အမြဲ လှုပ်ရှားနေတယ်။",
    "Messages keep coming until late, and Mopi feels he has to reply to every one.": "မက်ဆေ့ချ်တွေ ညနက်အထိ ဝင်လာနေပြီး Mopi က တစ်ခုချင်းစီကို ပြန်ရမယ်လို့ ခံစားရတယ်။",
    "He keeps the phone on his pillow so he won’t miss anything.": "ဘာမှ လွတ်မသွားအောင် ဖုန်းကို ခေါင်းအုံးပေါ် ထားတယ်။",
    "He wakes at every buzz and falls asleep in morning class.": "တုန်ခါတိုင်း နိုးလာပြီး မနက်အတန်းမှာ အိပ်ငိုက်နေတယ်။",
    "His teacher takes his phone for the day.": "ဆရာမက သူ့ဖုန်းကို တစ်နေ့လုံး သိမ်းထားတယ်။",
    "At home his brother laughs, “Just mute the group.”": "အိမ်မှာ အစ်ကိုက “group ကို mute လိုက်ပါလား” လို့ ရယ်ပြီး ပြောတယ်။",
    "Mopi worries his friends will think he’s ignoring them.": "သူငယ်ချင်းတွေက သူ လျစ်လျူရှုနေတယ်လို့ ထင်မှာကို Mopi စိုးရိမ်တယ်။",
    "Mopi plays guitar in the living room.": "Mopi ဧည့်ခန်းထဲမှာ ဂစ်တာ တီးနေတယ်။",
    "Cards show: 📍 Mandalay, Myanmar, a guitar lesson video, and Grandma saying: Play one more!": "ကတ်တွေမှာ- 📍 မန္တလေး၊ မြန်မာ၊ ဂစ်တာသင်ခန်းစာ ဗီဒီယိုနဲ့ အဖွားက- နောက်တစ်ပုဒ် တီးပါဦး!",
    "Mopi smiles at his phone.": "Mopi ဖုန်းကို ကြည့်ပြီး ပြုံးနေတယ်။",
    "Cards show the class group chat: homework, jokes and plans, and 63 new messages.": "ကတ်တွေမှာ အတန်း group chat- အိမ်စာ၊ ဟာသ၊ အစီအစဉ်တွေနဲ့ မက်ဆေ့ချ်အသစ် ၆၃ စောင်။",
    "Mopi lies on his bed at night with his phone.": "ညဘက် Mopi ဖုန်းကိုင်ပြီး ကုတင်ပေါ် လှဲနေတယ်။",
    "Cards say: phone on the pillow, every buzz wakes him, and asleep in morning class.": "ကတ်တွေမှာ- ခေါင်းအုံးပေါ်က ဖုန်း၊ တုန်ခါတိုင်း နိုးလာ၊ မနက်အတန်းမှာ အိပ်ငိုက်။",
    "Mopi stands holding his phone, worried.": "Mopi ဖုန်းကိုင်ပြီး စိုးရိမ်စွာ ရပ်နေတယ်။",
    "Cards say: Phone taken for the day, and his brother Ko Aung laughing: Just mute the group.": "ကတ်တွေမှာ- ဖုန်းကို တစ်နေ့လုံး သိမ်းခံရ၊ အစ်ကို Ko Aung က ရယ်ပြီး- group ကို mute လိုက်ပါလား။",
    "Mopi thinks: Will they think I’m ignoring them?": "Mopi တွေးတယ်- သူတို့က ငါ လျစ်လျူရှုနေတယ်လို့ ထင်မလား?",
    "In Mopi’s case, he loves learning guitar, but feeling he must answer every message costs him his sleep.": "Mopi ရဲ့ ကိစ္စမှာ ဂစ်တာသင်ရတာ နှစ်သက်ပေမယ့် မက်ဆေ့ချ်တိုင်း ပြန်ရမယ်လို့ ခံစားရတာက သူ့အိပ်ချိန်ကို ဆုံးရှုံးစေတယ်။",
    "In Mopi’s case, he plays for his grandmother, his classmates message late, his teacher takes his phone, and his brother laughs.": "Mopi ရဲ့ ကိစ္စမှာ အဖွားအတွက် တီးပြတယ်၊ အတန်းဖော်တွေက ညနက်အထိ မက်ဆေ့ချ်ပို့တယ်၊ ဆရာမက ဖုန်းသိမ်းတယ်၊ အစ်ကိုက ရယ်တယ်။",
    "In Mopi’s case, his phone sits on his pillow, so his bed is where the messages reach him all night.": "Mopi ရဲ့ ကိစ္စမှာ ဖုန်းက ခေါင်းအုံးပေါ်မှာ ရှိနေလို့ ကုတင်က မက်ဆေ့ချ်တွေ တစ်ညလုံး ရောက်လာတဲ့ နေရာ ဖြစ်နေတယ်။",
    "In Mopi’s case, online videos teach him guitar, while the class group chat keeps buzzing until late.": "Mopi ရဲ့ ကိစ္စမှာ အွန်လိုင်းဗီဒီယိုတွေက ဂစ်တာ သင်ပေးပြီး အတန်း group chat က ညနက်အထိ တုန်ခါနေတယ်။",
    "In Mopi’s case, the school takes his phone for a day, but no one has agreed when the class chat goes quiet at night.": "Mopi ရဲ့ ကိစ္စမှာ ကျောင်းက ဖုန်းကို တစ်နေ့ သိမ်းပေမယ့် ညဘက် အတန်း chat ဘယ်အချိန် ငြိမ်မလဲ ဘယ်သူမှ သဘောမတူရသေးဘူး။",
    "Guitar lessons from online videos": "အွန်လိုင်းဗီဒီယိုက ဂစ်တာသင်ခန်းစာ", "Playing for his grandmother": "အဖွားအတွက် တီးပြခြင်း",
    "Homework help in the class chat": "အတန်း chat မှာ အိမ်စာ အကူအညီ", "Replying to every message until late": "ညနက်အထိ မက်ဆေ့ချ်တိုင်း ပြန်ခြင်း",
    "Phone on his pillow all night": "တစ်ညလုံး ခေါင်းအုံးပေါ်က ဖုန်း", "Falling asleep in morning class": "မနက်အတန်းမှာ အိပ်ငိုက်ခြင်း",
    "e.g. Mute the class chat after 9 pm and tell my friends why": "ဥပမာ- ည ၉ နာရီနောက် အတန်း chat ကို mute လုပ်ပြီး သူငယ်ချင်းတွေကို အကြောင်းပြောမယ်",
    "Mopi, 16, lives in [Bago] and plays for his school football team.": "Mopi (၁၆ နှစ်) က [ပဲခူး] မှာ နေပြီး ကျောင်းဘောလုံးအသင်းမှာ ကစားတယ်။",
    "He posts match photos online, and his teammates cheer him on in the comments.": "ပွဲစဉ်ဓာတ်ပုံတွေကို အွန်လိုင်းမှာ တင်ပြီး အသင်းဖော်တွေက မှတ်ချက်တွေမှာ အားပေးကြတယ်။",
    "Someone makes a fake account with his name and photo, and uses it to send rude messages to his classmates.": "တစ်ယောက်ယောက်က သူ့နာမည်နဲ့ ဓာတ်ပုံကို သုံးပြီး အကောင့်အတုလုပ်ကာ အတန်းဖော်တွေဆီ ရိုင်းစိုင်းတဲ့ မက်ဆေ့ချ်တွေ ပို့တယ်။",
    "His classmates stop talking to him.": "အတန်းဖော်တွေက သူနဲ့ စကားမပြောကြတော့ဘူး။",
    "He can’t sleep and keeps checking what the fake account will post next.": "သူ မအိပ်နိုင်ဘဲ အကောင့်အတုက နောက် ဘာတင်မလဲ ဆက်စစ်နေတယ်။",
    "His father notices he skipped training.": "သူ လေ့ကျင့်ခန်း ပျက်ကွက်တာကို အဖေက သတိထားမိတယ်။",
    "“Just tired,” Mopi says.": "“ပင်ပန်းလို့ပါ” လို့ Mopi ပြောတယ်။",
    "He fears his father will blame him for posting photos at all.": "ဓာတ်ပုံတင်ခဲ့တာကိုကိုက အဖေက အပြစ်တင်မှာကို သူ ကြောက်တယ်။",
    "Mopi stands on the football field with his phone.": "Mopi ဖုန်းကိုင်ပြီး ဘောလုံးကွင်းပေါ်မှာ ရပ်နေတယ်။",
    "Cards show: a match photo posted, and teammates Kyaw and Htet commenting: What a goal!": "ကတ်တွေမှာ- တင်ထားတဲ့ ပွဲစဉ်ဓာတ်ပုံနဲ့ အသင်းဖော် Kyaw နဲ့ Htet ရဲ့ မှတ်ချက်- ဂိုးလှလိုက်တာ!",
    "Captain!": "ကပ္ပတိန်!",
    "Close-up of Mopi looking shocked at his phone.": "Mopi ဖုန်းကို အံ့ဩတုန်လှုပ်စွာ ကြည့်နေတဲ့ အနီးကပ်ပုံ။",
    "Cards show: a fake account with his name and photo, sending rude messages to classmates.": "ကတ်တွေမှာ- သူ့နာမည်နဲ့ ဓာတ်ပုံသုံးထားတဲ့ အကောင့်အတုက အတန်းဖော်တွေဆီ ရိုင်းစိုင်းတဲ့ မက်ဆေ့ချ် ပို့နေ။",
    "Mopi sits in a dark room late at night with his phone.": "ညနက်ပိုင်း အမှောင်ခန်းထဲမှာ Mopi ဖုန်းကိုင်ပြီး ထိုင်နေတယ်။",
    "Cards say: classmates not talking to him, and 1:50 am, checking the fake account again.": "ကတ်တွေမှာ- အတန်းဖော်တွေ စကားမပြော၊ နံနက် ၁:၅၀၊ အကောင့်အတုကို ထပ်စစ်နေ။",
    "At night, Mopi sits on the sofa while his father stands behind him.": "ညဘက် Mopi ဆိုဖာပေါ် ထိုင်နေပြီး အဖေက နောက်မှာ ရပ်နေတယ်။",
    "His father asks: You skipped training?": "အဖေက မေးတယ်- လေ့ကျင့်ခန်း ပျက်ခဲ့လား?",
    "Mopi says: Just tired.": "Mopi ပြောတယ်- ပင်ပန်းလို့ပါ။",
    "What best explains what’s happening to Mopi?": "Mopi မှာ ဖြစ်နေတာကို ဘယ်အဖြေက အကောင်းဆုံး ရှင်းပြလဲ?",
    "It’s only an online account, so Mopi should ignore it and move on quickly.": "အွန်လိုင်းအကောင့်တစ်ခုပဲမို့ Mopi က လျစ်လျူရှုပြီး မြန်မြန် မေ့လိုက်သင့်တယ်။",
    "Posting photos is the real problem, so Mopi should never post online again.": "ဓာတ်ပုံတင်တာက တကယ့်ပြဿနာမို့ Mopi က အွန်လိုင်းမှာ ဘယ်တော့မှ မတင်သင့်တော့ဘူး။",
    "His team supports him, but the fake account hurts and hiding it is risky.": "အသင်းက သူ့ကို အားပေးပေမယ့် အကောင့်အတုက ထိခိုက်စေပြီး ဖုံးထားတာ အန္တရာယ်ရှိတယ်။",
    "An online account can still cause real harm.": "အွန်လိုင်းအကောင့်တစ်ခုကလည်း တကယ့်ထိခိုက်မှုကို ဖြစ်စေနိုင်ပါတယ်။",
    "The fake account has cost Mopi his friends’ trust, his sleep and his training.": "အကောင့်အတုကြောင့် Mopi ဟာ သူငယ်ချင်းတွေရဲ့ ယုံကြည်မှု၊ အိပ်ချိန်နဲ့ လေ့ကျင့်ခန်းကို ဆုံးရှုံးခဲ့ရတယ်။",
    "Online and offline life are connected.": "အွန်လိုင်းနဲ့ အော့ဖ်လိုင်းဘဝ ဆက်စပ်နေပါတယ်။",
    "Look again: is posting the whole story?": "ပြန်ကြည့်ပါ- ပို့စ်တင်တာက ဇာတ်လမ်းတစ်ခုလုံးလား?",
    "You spotted that something is hurting Mopi.": "Mopi ကို တစ်ခုခုက ထိခိုက်နေတာကို သင် သတိထားမိပါတယ်။",
    "But sharing match photos is also how he connects with his team.": "ဒါပေမဲ့ ပွဲစဉ်ဓာတ်ပုံ မျှဝေတာက သူ အသင်းနဲ့ ဆက်သွယ်တဲ့ နည်းလမ်းလည်း ဖြစ်ပါတယ်။",
    "The problem is the person behind the fake account, not Mopi.": "ပြဿနာက အကောင့်အတုနောက်ကွယ်က လူပါ၊ Mopi မဟုတ်ပါဘူး။",
    "His team supports Mopi, while the fake account and staying quiet are making things worse.": "အသင်းက Mopi ကို အားပေးပြီး အကောင့်အတုနဲ့ နှုတ်ဆိတ်နေတာက အခြေအနေကို ပိုဆိုးစေတယ်။",
    "Tilo’s study notes": "Tilo ရဲ့ စာကျက်မှတ်စု", "Su Su": "Su Su", "Thank you! Your notes saved me 🙏": "ကျေးဇူးပါ! နင့်မှတ်စုကြောင့် အဆင်ပြေသွားတယ် 🙏",
    "Unknown account": "မသိတဲ့ အကောင့်", "I’ll share an edited photo of you with your class.": "မင်းရဲ့ ပြင်ထားတဲ့ ဓာတ်ပုံကို မင်းအတန်းကို မျှဝေမယ်။",
    "Posts stopped": "ပို့စ်တင်တာ ရပ်ထား", "2:30 am · checking again": "နံနက် ၂:၃၀ · ထပ်စစ်နေ", "Why are you so jumpy?": "ဘာလို့ ဒီလောက် လန့်လန့်ဖြန့်ဖြန့် ဖြစ်နေတာလဲ?",
    "Exam stress.": "စာမေးပွဲ စိတ်ဖိစီးလို့ပါ။", "📍 Mandalay, Myanmar": "📍 မန္တလေး၊ မြန်မာ", "Guitar lesson video": "ဂစ်တာသင်ခန်းစာ ဗီဒီယို", "Grandma": "အဖွား",
    "Play one more!": "နောက်တစ်ပုဒ် တီးပါဦး!", "Class group chat": "အတန်း group chat", "Homework · jokes · plans": "အိမ်စာ · ဟာသ · အစီအစဉ်",
    "63 new messages": "မက်ဆေ့ချ်အသစ် ၆၃ စောင်", "Phone on the pillow": "ခေါင်းအုံးပေါ်က ဖုန်း", "Every buzz wakes him": "တုန်ခါတိုင်း နိုးလာ",
    "Asleep in morning class": "မနက်အတန်းမှာ အိပ်ငိုက်", "Phone taken for the day": "ဖုန်းကို တစ်နေ့လုံး သိမ်းခံရ", "Ko Aung": "Ko Aung",
    "Just mute the group.": "group ကို mute လိုက်ပါလား။", "“Will they think I’m ignoring them?”": "“သူတို့က ငါ လျစ်လျူရှုနေတယ်လို့ ထင်မလား?”",
    "Match photo posted": "ပွဲစဉ်ဓာတ်ပုံ တင်ပြီး", "Kyaw": "Kyaw", "What a goal! ⚽": "ဂိုးလှလိုက်တာ! ⚽", "Htet": "Htet", "Captain! 🙌": "ကပ္ပတိန်! 🙌",
    "Fake account: Mopi": "အကောင့်အတု- Mopi", "Rude messages sent to classmates": "အတန်းဖော်တွေဆီ ရိုင်းစိုင်းတဲ့ မက်ဆေ့ချ် ပို့ထား",
    "Classmates not talking to him": "အတန်းဖော်တွေ စကားမပြော", "1:50 am · checking again": "နံနက် ၁:၅၀ · ထပ်စစ်နေ", "You skipped training?": "လေ့ကျင့်ခန်း ပျက်ခဲ့လား?",
    "Just tired.": "ပင်ပန်းလို့ပါ။",
}
LOCAL = {"my": MY}
VO_QUOTES = {"pretest": {"story4": ["af_sky", 0.98]}, "posttest": {"story4": ["am_puck", 0.98]}}


# revision 1 (ID draft from the agreed story; needs review by the ID lead and the country team)
WEB_NOTES = {
    "school": "His teacher takes his phone for the day after he falls asleep in class.",
    "people": "He plays guitar for his grandmother, his classmates message late, and his brother tells him to mute the group.",
    "rules": "No one has agreed when the class chat goes quiet at night.",
    "phone": "Online videos teach him guitar, but the class group chat keeps buzzing until late.",
    "home": "At night, his phone sits on his pillow, so every buzz wakes him."
}
VALS_THOUGHTS = ["“I feel happy when I play guitar for my grandmother.”", "“I feel sleepy in morning class.”"]
LOCAL.setdefault('my', {}).update({
    "His teacher takes his phone for the day after he falls asleep in class.": "အတန်းထဲမှာ အိပ်ပျော်သွားလို့ ဆရာက သူ့ဖုန်းကို တစ်နေ့လုံး သိမ်းထားတယ်။",
    "He plays guitar for his grandmother, his classmates message late, and his brother tells him to mute the group.": "သူက အဖွားအတွက် ဂီတာတီးပေးတယ်၊ အတန်းဖော်တွေက ညနက်အထိ မက်ဆေ့ချ်ပို့တယ်၊ အစ်ကိုက group ကို mute လုပ်လိုက်ဖို့ ပြောတယ်။",
    "No one has agreed when the class chat goes quiet at night.": "ညဘက် အတန်း chat ဘယ်အချိန် ငြိမ်သွားမလဲဆိုတာ ဘယ်သူမှ သဘောမတူညီရသေးဘူး။",
    "Online videos teach him guitar, but the class group chat keeps buzzing until late.": "အွန်လိုင်းဗီဒီယိုတွေက ဂီတာ သင်ပေးတယ်၊ ဒါပေမဲ့ အတန်း group chat က ညနက်အထိ မြည်နေတယ်။",
    "At night, his phone sits on his pillow, so every buzz wakes him.": "ညဘက် သူ့ဖုန်းက ခေါင်းအုံးပေါ်မှာ ရှိနေလို့ မြည်တိုင်း နိုးလာတယ်။",
    "“I feel happy when I play guitar for my grandmother.”": "“အဖွားအတွက် ဂီတာတီးပေးရရင် ပျော်တယ်။”",
    "“I feel sleepy in morning class.”": "“မနက်အတန်းမှာ အိပ်ငိုက်နေတယ်။”"
})
