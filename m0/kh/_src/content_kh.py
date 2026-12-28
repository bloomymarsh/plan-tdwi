"""Cambodia (m0/kh) content: stories, knowledge question, feedback and the lesson activities built on the story.
Source: agreed contextualized story table, Cambodia row (M0Y_Contextualized_Stories_KH_LA_MM). Story, question and feedback text are
verbatim from the table. Lesson activity wording (rings notes, mark cards, web notes, plan example) and the overlay cards are an ID
adaptation of the Cambodia story; they need review by the ID lead and the Cambodia country team ([bracketed] places and "Yeay" too).
Safeguarding: the pre-test story shows grooming warning signs (gifts, moving to another app, secrecy). Before release, add the localised
help and referral note (e.g. Child Helpline Cambodia 1280, to be confirmed by the country team).
Pictures: existing course scenes and the scene edits of other country builds only (no generated or redrawn images); see PRE_IMG etc.
Khmer translations by Claude; native review needed. Text uses a bundled subset of Noto Sans Khmer. Voice-over: no Khmer recordings;
Khmer and the new English story lines are read by the device voice (text-to-speech) where the device has one."""

PRE_STORY = [
    "Tilo, 14, lives with Yeay, her grandmother, in a village in [Kampong Cham]. Her parents work in [Thailand]. Every Sunday they video-call on the family’s only phone.",
    "Tilo posts photos on [Facebook] from the same phone. Her account is public, and one photo shows her school name. A stranger starts sending her friendly messages and phone credit.",
    "He asks her to move to another app and keep their chats “just between us.” Tilo feels uneasy, checks her messages at night and sleeps badly.",
    "Yeay asks why she looks so worried. “It’s nothing,” Tilo says. If Yeay takes the phone away, there will be no more Sunday calls with her parents.",
]
PRE_ALT = [
    "Tilo smiles on a video call on the family phone. Cards show: 📍 Kampong Cham, Cambodia, Sunday video call with Mum and Dad in Thailand.",
    "Tilo sits at her desk with the phone on a stand. Cards show: public account, a photo with her school name, and a stranger: Nice photo! Here’s some phone credit.",
    "Tilo lies in bed at night, looking at her phone. Cards show the stranger: Let’s move to another app. Keep it just between us. A card says: 1:00 am.",
    "Tilo and Yeay in the kitchen. Yeay asks: Why do you look so worried? Tilo says: It’s nothing.",
]
PRE_IMG = {"s1": "m0/ph/_src/scenes/pre_s1.png", "s2": "m0/id/pretest/img/s1.webp", "s3": "m0/ph/pretest/img/s3.webp", "s4": "m0/id/pretest/img/s4.webp"}
PRE_K = {
    "question": "What best explains what’s happening to Tilo?",
    "options": [
        "He is only being kind and friendly, so there is nothing for Tilo to worry about.",
        "[Facebook] is the real problem, so Yeay should keep the phone away from Tilo now.",
        "Family calls help, but the stranger is a warning sign and hiding it is unsafe.",
    ],
    "feedback": [
        ("Not quite", "Friendly doesn’t always mean safe.",
         "Gifts, moving to another app and keeping chats secret are warning signs. Tilo’s uneasy feeling and lost sleep are telling her that something is wrong."),
        ("Almost", "Look again: would losing the phone fix it?",
         "You spotted the risk. But the phone is also Tilo’s link to her parents. Taking it away would cut that link, and she’d be even less likely to speak up next time."),
        ("That’s right!", "You saw how the pieces fit together.",
         "Good thinking. Calls with her parents support Tilo, while the stranger’s requests are warning signs, and keeping them secret puts her at risk. Seeing this clearly is the first step to digital thriving."),
    ],
}

LESSON_STORY = [
    "Mopi, 15, lives in [Battambang] with his mother and two little sisters. His mother sells vegetables at the market from dawn, so after school Mopi looks after the girls.",
    "The family phone helps. Mopi learns English from free videos, and his class group chat shares homework. On weekends he calls his cousin in [Phnom Penh].",
    "At night he plays a game that rewards him for logging in every day. To keep his 60-day streak, he plays even when the data is almost gone and it’s past midnight.",
    "One morning he oversleeps, and his sisters are late for school. His mother asks what happened. “I was just tired,” Mopi says, and keeps the streak to himself.",
]
LESSON_ALT = [
    "Mopi at home with the younger children. Cards show: 📍 Battambang, Cambodia, Mum at the market from dawn, and after school, Mopi looks after his sisters.",
    "Mopi smiles on a video call with his cousin. Cards show: free English videos, class group chat: homework, and weekend call with his cousin in Phnom Penh.",
    "Mopi lies in a dark room with his phone, a clock on the wall. Cards show: 60-day streak, data almost gone, and 12:40 am.",
    "Mopi sits on the sofa with his phone while his mother asks him something. She asks: What happened this morning? Mopi says: I was just tired.",
]
LESSON_IMG = {"st1": "m0/th/lesson/img/st1.webp", "st2": "m0/br/lesson/img/st2.webp", "st3": "m0/id/lesson/img/st3.webp",
              "st4": "m0/my/lesson/img/st4.webp", "st5": "m0/th/lesson/img/st5.webp"}
RINGS_MOPI = {
    "me": "In Mopi’s case, he feels proud of his streak, but late nights leave him too tired for the morning.",
    "people": "In Mopi’s case, his mother works from dawn, his sisters need him, and his cousin and classmates keep him connected.",
    "places": "In Mopi’s case, home is where he looks after his sisters and where the phone stays with him at night.",
    "platforms": "In Mopi’s case, the game rewards him for logging in every day, so he keeps playing past midnight.",
    "rules": "In Mopi’s case, the family shares one phone and prepaid data, but there is no agreement about night-time use.",
}
MARK_CARDS = [
    ("Free English videos", "star"), ("Class group chat for homework", "star"), ("Weekend calls with his cousin", "star"),
    ("Playing past midnight to keep the streak", "bang"), ("Using the last of the data on the game", "bang"), ("Oversleeping, and his sisters are late", "bang"),
]
PLAN_MOPI_PH = "e.g. Put the phone away at 10 pm, even if the streak breaks"

POST_STORY = [
    "Mopi, 15, lives in [Siem Reap]. After school he films short dance videos with his friends and posts them on [TikTok]. Making them is the best part of his week.",
    "Lately he checks the likes every few minutes. When one video gets fewer views, a classmate jokes, “Flop again?” and the others laugh.",
    "Mopi starts deleting videos that don’t do well and stops practising with his friends. At night he refreshes the app instead of sleeping.",
    "His mother asks why he stopped dancing. “I just got bored,” he says. He doesn’t want anyone to know the jokes hurt.",
]
POST_ALT = [
    "Mopi stands in his room holding his phone, ready to film. Cards show: 📍 Siem Reap, dance video with friends, posted on TikTok.",
    "Close-up of Mopi looking shocked at his phone. Cards show: 23 views, and a classmate: Flop again? 😂",
    "Mopi sits in a dark room, his face lit by the phone. Cards show: Video deleted, Practice with friends: skipped, and 12:15 am.",
    "Mopi sits on the sofa while his parents look on. His mother asks: Why did you stop dancing? Mopi says: I just got bored.",
]
POST_IMG = {"s1": "m0/vn/lesson/img/st1.webp", "s2": "m0/br/posttest/img/s3.webp", "s3": "m0/br/posttest/img/s4.webp", "s4": "m0/tl/lesson/img/st4.webp"}
POST_K = {
    "question": "What best explains what’s happening to Mopi?",
    "options": [
        "It’s just a joke about views, so Mopi should laugh it off and keep posting.",
        "[TikTok] is the real problem, so Mopi should delete the app and stop dancing.",
        "Dancing with friends helps, but chasing likes and hiding the hurt harm him.",
    ],
    "feedback": [
        ("Not quite", "A joke can still hurt.",
         "Mopi has stopped dancing with his friends and is losing sleep over likes. That’s a sign something is wrong, not that he can’t take a joke."),
        ("Almost", "Look again: is the app the whole story?",
         "You spotted that something is hurting Mopi. But making videos with his friends is what he loves most. Quitting would take that away and still leave him alone with the hurt."),
        ("That’s right!", "You saw how the pieces fit together.",
         "Good thinking. Dancing with his friends supports Mopi, while chasing likes, the jokes and staying quiet are wearing him down. Seeing this clearly is the first step to digital thriving."),
    ],
}

PRE_OV = r'''[
    ov => { ov.appendChild(D(txt("div", "tagname", "left:430px;top:60px", "📍 Kampong Cham, Cambodia"), .1));
            IDC(ov, 1240, 60, 620, .3, [{ icon: "📹", msg: "Sunday video call", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { icon: "👩", who: "Mum and Dad", msg: "Working in Thailand", bg: "#F4F4F4" },
                                        { icon: "📱", msg: "The family’s only phone", bg: "#ECFAF7" }]); },
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "🌐", msg: "Public account", bg: "#F4F4F4" }, { icon: "📷", msg: "Photo shows her school name", bg: "#FFEBEE", fg: "#C62828" },
                                      { icon: "👤", who: "Stranger", msg: "Nice photo! Here’s some phone credit 🎁", bg: "#F4F4F4" }]),
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "👤", who: "Stranger", msg: "Let’s move to another app. Keep it just between us.", big: 1, bg: "#FFEBEE", fg: "#C62828" },
                                      { icon: "🕐", msg: "1:00 am", bg: "#F0E5F4", fg: "var(--P)" }]),
    ov => { IDC(ov, 1240, 60, 620, .3, [{ icon: "👵", who: "Yeay", msg: "Why do you look so worried?", bg: "#F0E5F4" }]);
            IDC(ov, 1240, 290, 620, 1.6, [{ av: "av_tilo", who: "Tilo", msg: "It’s nothing.", bg: "#E3F7FD" }]); }
  ]'''
LESSON_OV = r'''[
    ov => { ov.appendChild(D(txt("div", "tagname", "left:430px;top:60px", "📍 Battambang, Cambodia"), .1));
            IDC(ov, 1260, 60, 600, .4, [{ icon: "🥬", who: "Mum", msg: "At the market from dawn", bg: "#F4F4F4" }, { icon: "👧", msg: "After school: Mopi looks after his sisters", bg: "#ECFAF7" }]); },
    ov => IDC(ov, 1260, 60, 600, .2, [{ icon: "🎧", msg: "Free English videos", bg: "#ECFAF7" }, { icon: "💬", who: "Class group chat", msg: "Homework for tomorrow", bg: "#F4F4F4" },
                                      { icon: "📹", msg: "Weekend call · cousin in Phnom Penh", bg: "#F0E5F4", fg: "var(--P)" }]),
    ov => IDC(ov, 1260, 60, 600, .3, [{ icon: "🔥", msg: "60-day streak", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { icon: "📶", msg: "Data almost gone", bg: "#FFEBEE", fg: "#C62828" },
                                      { icon: "🕐", msg: "12:40 am", bg: "#F4F4F4" }]),
    ov => { IDC(ov, 1260, 60, 600, .3, [{ icon: "👩", who: "Mum", msg: "What happened this morning?", bg: "#F0E5F4" }]);
            IDC(ov, 1260, 290, 600, 1.6, [{ av: "head_mopi", who: "Mopi", msg: "I was just tired.", bg: "#E3F7FD" }]); },
    () => {}
  ]'''
POST_OV = r'''[
    ov => { ov.appendChild(D(txt("div", "tagname", "left:430px;top:60px", "📍 Siem Reap"), .1));
            IDC(ov, 1240, 60, 620, .3, [{ icon: "💃", msg: "Dance video with friends", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { icon: "▶", msg: "Posted on TikTok", bg: "#F4F4F4" }]); },
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "👁", msg: "23 views", bg: "#F4F4F4" }, { av: "av_bank2", who: "Classmate", msg: "Flop again? 😂", big: 1, bg: "#FFEBEE", fg: "#C62828" }]),
    ov => IDC(ov, 1240, 60, 620, .3, [{ icon: "🗑", msg: "Video deleted", bg: "#F4F4F4" }, { icon: "💃", msg: "Practice with friends: skipped", bg: "#FFEBEE", fg: "#C62828" },
                                      { icon: "🕧", msg: "12:15 am", bg: "#F0E5F4", fg: "var(--P)" }]),
    ov => { IDC(ov, 1240, 60, 620, .3, [{ icon: "👩", who: "Mum", msg: "Why did you stop dancing?", bg: "#F0E5F4" }]);
            IDC(ov, 1240, 290, 620, 1.6, [{ av: "mopi", who: "Mopi", msg: "I just got bored.", bg: "#E3F7FD" }]); }
  ]'''

COUNTRY = "Cambodia"
COUNTRY_L = {"km": "កម្ពុជា"}

# revision 1 (ID draft from the agreed story; needs review by the ID lead and the country team)
WEB_NOTES = {
    "school": "His class group chat shares homework, and he learns English from free videos.",
    "people": "His mother works at the market from dawn, so after school he looks after his two sisters.",
    "rules": "The family shares one phone and prepaid data, but nobody has agreed when it goes down at night.",
    "phone": "The game rewards him for logging in every day, so he plays to keep his 60-day streak.",
    "home": "At night the phone stays with him, and he plays past midnight.",
}
VALS_THOUGHTS = ["“I feel proud when I learn new English words.”", "“I feel bad when my sisters are late because of me.”"]

from content_kh_km import KM   # Khmer lines (screen = voice)
LOCAL = {"km": KM}
