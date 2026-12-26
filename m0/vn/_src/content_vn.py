"""Viet Nam (m0/vn) content: stories, knowledge question, feedback and the lesson activities built on the story.
Source: agreed contextualized story table (Viet Nam row). Story, question and feedback text are verbatim from the table.
Lesson activity wording (rings notes, mark cards, plan example), the overlay cards and the names Linh, Khoa, Nam and cô Hương are an ID
adaptation of the Viet Nam story; they need review by the ID lead and the Viet Nam country team.
Pictures reuse existing Mopi/Tilo scenes and studio renders with local edits (scenes.py); pre s1 uses the studio Mopi & Tilo cut-out as
Tilo and a classmate. Vietnamese translations by Claude; native review needed."""

PRE_STORY = [
    "During breaks, Tilo’s [Zalo] group helps her and her classmates with maths. They post how they solved each problem. Some breaks, though, they just scroll [TikTok] side by side and barely talk.",
    "Since January, students at her school in [Ho Chi Minh City] lock their phones away all day, even at recess.",
    "At dinner Tilo asks, “[Mẹ], why can’t we use phones at school? [Zalo] helped me with maths.” [Mẹ] keeps scrolling. “Phones are bad for kids. The school knows best.”",
    "Tilo goes quiet. Her phone helped her learn. So why is it only bad when she has it?",
]
PRE_ALT = [
    "Tilo and a classmate stand side by side in the school library, each looking at a screen. Cards show the Zalo maths group with a worked answer, and TikTok scrolling side by side.",
    "Tilo sits in the school library in a hoodie, looking down. Cards say: 📍 Ho Chi Minh City, and phones locked away all day, even at recess.",
    "Tilo and her mother in the kitchen. Tilo asks: Mẹ, why can’t we use phones at school? Mẹ, scrolling her phone, says: Phones are bad for kids. The school knows best.",
    "Tilo stands alone in the living room, holding her phone, thinking: So why is it only bad when I have it?",
]
PRE_IMG = {"s1": "pre_s1.png", "s2": "m0/id/pretest/img/s3.webp", "s3": "m0/id/pretest/img/s4.webp", "s4": "pre_s4.png"}
PRE_K = {
    "question": "What best explains what’s happening to Tilo?",
    "options": [
        "Her school is just strict, so Tilo’s break habits don’t need to change.",
        "[Mẹ] is right that phones are bad, so Tilo should quit the group too.",
        "[Zalo] at break helps her, but scrolling [TikTok] side by side doesn’t.",
    ],
    "feedback": [
        ("Not quite", "The rule isn’t the whole story.",
         "Even before the rule, some of Tilo’s breaks went to scrolling side by side instead of talking. How she uses her phone still matters."),
        ("Almost", "Look again: is the phone itself the problem?",
         "[Mẹ]’s answer was short, but the [Zalo] group really did help Tilo learn. Quitting it would take that away and wouldn’t change the scrolling."),
        ("That’s right!", "You saw how the pieces fit together.",
         "Good thinking. The [Zalo] group supports Tilo’s learning, while scrolling [TikTok] side by side pulls her away from her friends. A phone isn’t simply good or bad; what she uses it for matters."),
    ],
}

LESSON_STORY = [
    "Mopi, 13, lives in [Hà Nội] with his parents and grandparents. Every evening he plays an online team game with his classmates.",
    "The game is where his closest friends talk, and he has picked up teamwork and some English. He’s also kept a 120-day login streak for rare rewards.",
    "When his grandmother calls him to dinner, he says, “Two more minutes,” and eats at his desk again.",
    "His father stands at the door. “One more night like this and I’ll sell the computer.” Mopi logs back in after everyone is asleep.",
]
LESSON_ALT = [
    "Mopi plays a game with headphones on, focused. Cards show: 📍 Hà Nội, Viet Nam, and an evening team game with classmates.",
    "Mopi smiles while gaming with headphones. Cards show: team chat with friends Khoa and Nam, Good game!, and a 120-day login streak with a rare reward.",
    "Mopi at his desk at night with his phone and laptop. Grandma calls: Dinner’s ready! Mopi answers: Two more minutes.",
    "At night, Mopi sits on the sofa while his father stands behind him. His father says: One more night like this and I’ll sell the computer. A card says: 1:15 am, logged back in.",
]
LESSON_IMG = {"st1": "lesson_st1.png", "st2": "m0/id/posttest/img/s1.webp", "st3": "m0/br/_src/scenes/lesson_st3.png", "st4": "m0/br/_src/scenes/lesson_st4.png",
              "st5": "m0/th/lesson/img/st5.webp"}
RINGS_MOPI = {
    "me": "In Mopi’s case, the game gives him friends, teamwork and some English, but he can’t stop when dinner is called.",
    "people": "In Mopi’s case, his closest friends talk in the game, his grandmother calls him to dinner, and his father threatens to sell the computer.",
    "places": "In Mopi’s case, he games at his desk at home and eats there too, away from the family table.",
    "platforms": "In Mopi’s case, a 120-day login streak with rare rewards keeps pulling him back, even after everyone is asleep.",
    "rules": "In Mopi’s case, the only rule is his father’s threat, so Mopi just logs back in when no one is watching.",
}
MARK_CARDS = [
    ("Talking with his closest friends in the game", "star"), ("Learning teamwork and some English", "star"), ("Team games with his classmates", "star"),
    ("A 120-day login streak for rewards", "bang"), ("Eating dinner at his desk again", "bang"), ("Logging back in after everyone sleeps", "bang"),
]
PLAN_MOPI_PH = "e.g. Eat dinner with the family first, then play until 9 pm"

POST_STORY = [
    "Mopi, 15, lives in [Đà Nẵng] and plays basketball with his friends after school. Their group chat plans every game.",
    "Phones stay in bags during school. When Mopi checks his after class, dozens of messages are waiting, and his friends tease him for replying late.",
    "Now he replies late into the night. He misses easy shots at practice and falls asleep in class.",
    "His teacher asks if anything is wrong. “No, [cô],” Mopi says. He doesn’t want her to think he breaks the phone rule.",
]
POST_ALT = [
    "Mopi stands at home texting on his phone. Cards show the basketball group chat: Linh: Game at 5 pm? Khoa: I’m in! Mopi: See you there!",
    "Close-up of Mopi checking his phone after class. Cards say: 48 new messages, and Linh teasing: Finally! Slowest reply ever 😂",
    "Mopi lies on his bed late at night, phone in hand. Cards say: 12:50 am, still replying, missed shots at practice, and asleep in class.",
    "Mopi and a classmate with their teacher. The teacher asks: Is anything wrong, Mopi? Mopi says: No, cô.",
]
POST_IMG = {"s1": "post_s1.png", "s2": "post_s2.png", "s3": "post_s3.png", "s4": "post_s4.png"}
POST_K = {
    "question": "What best explains what’s happening to Mopi?",
    "options": [
        "It’s just friendly teasing, so Mopi should reply faster and stop worrying.",
        "His phone is the real problem, so his teacher should take it every day.",
        "His team helps, but always replying wears him out and silence hurts.",
    ],
    "feedback": [
        ("Not quite", "Small pressures can add up.",
         "Mopi is losing sleep, missing shots and falling asleep in class. The pressure to always reply is affecting his real life."),
        ("Almost", "Look again: would taking the phone fix it?",
         "You spotted that something is wearing Mopi down. But the chat is also how his team plans their games. Taking the phone would cut him off without easing the pressure."),
        ("That’s right!", "You saw how the pieces fit together.",
         "Good thinking. His basketball friends support Mopi, while the pressure to always reply and keeping it to himself are wearing him down. Seeing this clearly is the first step to digital thriving."),
    ],
}

PRE_OV = r'''[
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "💬", who: "Zalo · Maths group", msg: "Question 3: here’s how I solved it ✏️", bg: "#ECFAF7" },
                                      { icon: "▶", msg: "TikTok, side by side", bg: "#F4F4F4" }]),
    ov => { ov.appendChild(D(txt("div", "tagname", "left:430px;top:60px", "📍 Ho Chi Minh City"), .1));
            IDC(ov, 1240, 60, 620, .3, [{ icon: "🔒", msg: "Phones locked away all day, even at recess", big: 1, bg: "#FFEBEE", fg: "#C62828" }]); },
    ov => { IDC(ov, 1240, 60, 620, .3, [{ av: "av_tilo", who: "Tilo", msg: "Mẹ, why can’t we use phones at school?", bg: "#E3F7FD" }]);
            IDC(ov, 1240, 300, 620, 1.6, [{ icon: "👩", who: "Mẹ", msg: "Phones are bad for kids. The school knows best.", bg: "#F0E5F4" }]); },
    ov => IDT(ov, 1180, 120, 700, .4, "“So why is it only bad when I have it?”")
  ]'''
LESSON_OV = r'''[
    ov => { ov.appendChild(D(txt("div", "tagname", "left:430px;top:60px", "📍 Hà Nội, Viet Nam"), .1));
            IDC(ov, 1260, 60, 600, .4, [{ icon: "🎮", msg: "Evening team game with classmates", big: 1, bg: "#F0E5F4", fg: "var(--P)" }]); },
    ov => IDC(ov, 1260, 60, 600, .2, [{ av: "av_bank2", who: "Khoa", msg: "Good game! 🙌" }, { icon: "🗣", who: "Nam", msg: "Nice teamwork!", bg: "#ECFAF7" },
                                      { icon: "🔥", msg: "Login streak: 120 days · rare reward", big: 1, bg: "#FFEBEE", fg: "#C62828" }]),
    ov => { IDC(ov, 1260, 60, 600, .3, [{ icon: "👵", who: "Grandma", msg: "Dinner’s ready!", bg: "#F0E5F4" }]);
            IDC(ov, 1260, 290, 600, 1.6, [{ av: "head_mopi", who: "Mopi", msg: "Two more minutes.", bg: "#E3F7FD" }]); },
    ov => { IDC(ov, 1260, 60, 600, .3, [{ icon: "👨", who: "Father", msg: "One more night like this and I’ll sell the computer.", bg: "#F0E5F4" }]);
            IDC(ov, 1260, 320, 600, 1.6, [{ icon: "🕐", msg: "1:15 am · logged back in", bg: "#FFEBEE", fg: "#C62828" }]); },
    () => {}
  ]'''
POST_OV = r'''[
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "🏀", msg: "Basketball group", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { av: "av_shone", who: "Linh", msg: "Game at 5 pm?" },
                                      { av: "av_bank2", who: "Khoa", msg: "I’m in!" }, { av: "mopi", who: "Mopi", msg: "See you there!", bg: "#E3F7FD" }]),
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "💬", msg: "48 new messages", big: 1, bg: "#F0E5F4", fg: "var(--P)" },
                                      { av: "av_shone", who: "Linh", msg: "Finally! Slowest reply ever 😂", bg: "#F4F4F4" }]),
    ov => IDC(ov, 1240, 60, 620, .3, [{ icon: "🕐", msg: "12:50 am · still replying", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { icon: "🏀", msg: "Missed easy shots", bg: "#F4F4F4" },
                                      { icon: "😴", msg: "Asleep in class", bg: "#FFEBEE", fg: "#C62828" }]),
    ov => { IDC(ov, 1240, 60, 620, .3, [{ icon: "👩‍🏫", who: "Cô Hương", msg: "Is anything wrong, Mopi?", bg: "#F0E5F4" }]);
            IDC(ov, 1240, 290, 620, 1.6, [{ av: "mopi", who: "Mopi", msg: "No, cô.", bg: "#E3F7FD" }]); }
  ]'''

COUNTRY = "Viet Nam"
COUNTRY_L = {"vi": "Việt Nam"}
VI = {
    "During breaks, Tilo’s [Zalo] group helps her and her classmates with maths.": "Trong giờ ra chơi, nhóm [Zalo] của Tilo giúp cô và các bạn cùng lớp học toán.",
    "They post how they solved each problem.": "Các bạn đăng cách mình giải từng bài.",
    "Some breaks, though, they just scroll [TikTok] side by side and barely talk.": "Nhưng có những giờ ra chơi, các bạn chỉ ngồi cạnh nhau lướt [TikTok] và hầu như không nói chuyện.",
    "Since January, students at her school in [Ho Chi Minh City] lock their phones away all day, even at recess.": "Từ tháng Một, học sinh ở trường của Tilo tại [Thành phố Hồ Chí Minh] phải cất khóa điện thoại cả ngày, kể cả giờ ra chơi.",
    "At dinner Tilo asks, “[Mẹ], why can’t we use phones at school?": "Trong bữa tối, Tilo hỏi: “[Mẹ] ơi, sao tụi con không được dùng điện thoại ở trường?",
    "[Zalo] helped me with maths.”": "[Zalo] đã giúp con học toán mà.”",
    "[Mẹ] keeps scrolling.": "[Mẹ] vẫn tiếp tục lướt điện thoại.",
    "“Phones are bad for kids.": "“Điện thoại không tốt cho trẻ con.",
    "The school knows best.”": "Nhà trường biết điều gì là tốt nhất.”",
    "Tilo goes quiet.": "Tilo im lặng.",
    "Her phone helped her learn.": "Điện thoại đã giúp cô học.",
    "So why is it only bad when she has it?": "Vậy tại sao nó chỉ xấu khi cô dùng?",
    "Tilo and a classmate stand side by side in the school library, each looking at a screen.": "Tilo và một bạn cùng lớp đứng cạnh nhau trong thư viện trường, mỗi người nhìn vào một màn hình.",
    "Cards show the Zalo maths group with a worked answer, and TikTok scrolling side by side.": "Các thẻ cho thấy nhóm toán trên Zalo với một lời giải, và cảnh cùng nhau lướt TikTok.",
    "Tilo sits in the school library in a hoodie, looking down.": "Tilo mặc áo hoodie ngồi trong thư viện trường, cúi nhìn xuống.",
    "Cards say: 📍 Ho Chi Minh City, and phones locked away all day, even at recess.": "Các thẻ ghi: 📍 Thành phố Hồ Chí Minh, và điện thoại bị cất khóa cả ngày, kể cả giờ ra chơi.",
    "Tilo and her mother in the kitchen.": "Tilo và mẹ ở trong bếp.",
    "Tilo asks: Mẹ, why can’t we use phones at school?": "Tilo hỏi: Mẹ ơi, sao tụi con không được dùng điện thoại ở trường?",
    "Mẹ, scrolling her phone, says: Phones are bad for kids.": "Mẹ vừa lướt điện thoại vừa nói: Điện thoại không tốt cho trẻ con.",
    "The school knows best.": "Nhà trường biết điều gì là tốt nhất.",
    "Tilo stands alone in the living room, holding her phone, thinking: So why is it only bad when I have it?": "Tilo đứng một mình trong phòng khách, cầm điện thoại và nghĩ: Vậy tại sao nó chỉ xấu khi mình dùng?",
    "What best explains what’s happening to Tilo?": "Điều nào giải thích đúng nhất chuyện đang xảy ra với Tilo?",
    "Her school is just strict, so Tilo’s break habits don’t need to change.": "Chỉ là trường nghiêm khắc, nên thói quen giờ ra chơi của Tilo không cần thay đổi.",
    "[Mẹ] is right that phones are bad, so Tilo should quit the group too.": "[Mẹ] nói đúng là điện thoại có hại, nên Tilo cũng nên rời nhóm.",
    "[Zalo] at break helps her, but scrolling [TikTok] side by side doesn’t.": "[Zalo] giờ ra chơi giúp cô, còn ngồi cạnh nhau lướt [TikTok] thì không.",
    "The rule isn’t the whole story.": "Quy định không phải là toàn bộ câu chuyện.",
    "Even before the rule, some of Tilo’s breaks went to scrolling side by side instead of talking.": "Ngay cả trước khi có quy định, một số giờ ra chơi của Tilo đã dành để ngồi cạnh nhau lướt điện thoại thay vì trò chuyện.",
    "How she uses her phone still matters.": "Cách cô dùng điện thoại vẫn quan trọng.",
    "Look again: is the phone itself the problem?": "Xem lại nhé: bản thân chiếc điện thoại có phải là vấn đề không?",
    "[Mẹ]’s answer was short, but the [Zalo] group really did help Tilo learn.": "Câu trả lời của [Mẹ] rất ngắn, nhưng nhóm [Zalo] thực sự đã giúp Tilo học.",
    "Quitting it would take that away and wouldn’t change the scrolling.": "Rời nhóm sẽ mất đi điều đó mà cũng không thay đổi việc lướt điện thoại.",
    "The [Zalo] group supports Tilo’s learning, while scrolling [TikTok] side by side pulls her away from her friends.": "Nhóm [Zalo] hỗ trợ việc học của Tilo, còn việc ngồi cạnh nhau lướt [TikTok] kéo cô xa bạn bè.",
    "A phone isn’t simply good or bad; what she uses it for matters.": "Điện thoại không đơn giản là tốt hay xấu; điều quan trọng là cô dùng nó để làm gì.",
    "Mopi, 13, lives in [Hà Nội] with his parents and grandparents.": "Mopi, 13 tuổi, sống ở [Hà Nội] cùng bố mẹ và ông bà.",
    "Every evening he plays an online team game with his classmates.": "Tối nào cậu cũng chơi một trò chơi trực tuyến theo đội với các bạn cùng lớp.",
    "The game is where his closest friends talk, and he has picked up teamwork and some English.": "Trò chơi là nơi những người bạn thân nhất của cậu trò chuyện, và cậu đã học được tinh thần đồng đội cùng một chút tiếng Anh.",
    "He’s also kept a 120-day login streak for rare rewards.": "Cậu cũng giữ chuỗi đăng nhập 120 ngày để nhận phần thưởng hiếm.",
    "When his grandmother calls him to dinner, he says, “Two more minutes,” and eats at his desk again.": "Khi bà gọi xuống ăn tối, cậu nói: “Hai phút nữa thôi ạ,” rồi lại ăn ở bàn học.",
    "His father stands at the door.": "Bố đứng ở cửa.",
    "“One more night like this and I’ll sell the computer.”": "“Thêm một tối như thế này nữa là bố bán máy tính.”",
    "Mopi logs back in after everyone is asleep.": "Mopi đăng nhập lại sau khi cả nhà đã ngủ.",
    "Mopi plays a game with headphones on, focused.": "Mopi đeo tai nghe, tập trung chơi game.",
    "Cards show: 📍 Hà Nội, Viet Nam, and an evening team game with classmates.": "Các thẻ cho thấy: 📍 Hà Nội, Việt Nam, và trò chơi theo đội buổi tối với các bạn cùng lớp.",
    "Mopi smiles while gaming with headphones.": "Mopi mỉm cười khi đeo tai nghe chơi game.",
    "Cards show: team chat with friends Khoa and Nam, Good game!, and a 120-day login streak with a rare reward.": "Các thẻ cho thấy: trò chuyện trong đội với các bạn Khoa và Nam, Chơi hay lắm!, và chuỗi đăng nhập 120 ngày kèm phần thưởng hiếm.",
    "Mopi at his desk at night with his phone and laptop.": "Mopi ngồi ở bàn học vào ban đêm với điện thoại và máy tính.",
    "Grandma calls: Dinner’s ready!": "Bà gọi: Ăn cơm thôi!",
    "Mopi answers: Two more minutes.": "Mopi đáp: Hai phút nữa thôi ạ.",
    "At night, Mopi sits on the sofa while his father stands behind him.": "Buổi tối, Mopi ngồi trên ghế sofa trong khi bố đứng phía sau.",
    "His father says: One more night like this and I’ll sell the computer.": "Bố nói: Thêm một tối như thế này nữa là bố bán máy tính.",
    "A card says: 1:15 am, logged back in.": "Một thẻ ghi: 1:15 sáng, đã đăng nhập lại.",
    "In Mopi’s case, the game gives him friends, teamwork and some English, but he can’t stop when dinner is called.": "Với Mopi, trò chơi cho cậu bạn bè, tinh thần đồng đội và một chút tiếng Anh, nhưng cậu không dừng được khi được gọi ăn tối.",
    "In Mopi’s case, his closest friends talk in the game, his grandmother calls him to dinner, and his father threatens to sell the computer.": "Với Mopi, những người bạn thân nhất trò chuyện trong game, bà gọi cậu ăn tối, còn bố dọa sẽ bán máy tính.",
    "In Mopi’s case, he games at his desk at home and eats there too, away from the family table.": "Với Mopi, cậu chơi game ở bàn học tại nhà và ăn luôn ở đó, xa mâm cơm gia đình.",
    "In Mopi’s case, a 120-day login streak with rare rewards keeps pulling him back, even after everyone is asleep.": "Với Mopi, chuỗi đăng nhập 120 ngày với phần thưởng hiếm cứ kéo cậu quay lại, kể cả khi cả nhà đã ngủ.",
    "In Mopi’s case, the only rule is his father’s threat, so Mopi just logs back in when no one is watching.": "Với Mopi, quy định duy nhất là lời dọa của bố, nên Mopi cứ đăng nhập lại khi không ai để ý.",
    "Talking with his closest friends in the game": "Trò chuyện với bạn thân trong game", "Learning teamwork and some English": "Học tinh thần đồng đội và một chút tiếng Anh",
    "Team games with his classmates": "Chơi theo đội với các bạn cùng lớp", "A 120-day login streak for rewards": "Chuỗi đăng nhập 120 ngày để nhận thưởng",
    "Eating dinner at his desk again": "Lại ăn tối ở bàn học", "Logging back in after everyone sleeps": "Đăng nhập lại khi cả nhà đã ngủ",
    "e.g. Eat dinner with the family first, then play until 9 pm": "VD: Ăn tối cùng gia đình trước, rồi chơi đến 9 giờ tối",
    "Mopi, 15, lives in [Đà Nẵng] and plays basketball with his friends after school.": "Mopi, 15 tuổi, sống ở [Đà Nẵng] và chơi bóng rổ với bạn bè sau giờ học.",
    "Their group chat plans every game.": "Nhóm chat của các bạn lên kế hoạch cho mọi trận đấu.",
    "Phones stay in bags during school.": "Trong giờ học, điện thoại phải để trong cặp.",
    "When Mopi checks his after class, dozens of messages are waiting, and his friends tease him for replying late.": "Khi Mopi kiểm tra điện thoại sau giờ học, hàng chục tin nhắn đang chờ, và bạn bè trêu cậu vì trả lời muộn.",
    "Now he replies late into the night.": "Giờ cậu trả lời tin nhắn đến tận khuya.",
    "He misses easy shots at practice and falls asleep in class.": "Cậu ném trượt những cú dễ khi tập luyện và ngủ gật trong lớp.",
    "His teacher asks if anything is wrong.": "Cô giáo hỏi cậu có chuyện gì không.",
    "“No, [cô],” Mopi says.": "“Dạ không, [cô] ạ,” Mopi nói.",
    "He doesn’t want her to think he breaks the phone rule.": "Cậu không muốn cô nghĩ rằng cậu vi phạm quy định về điện thoại.",
    "Mopi stands at home texting on his phone.": "Mopi đứng ở nhà nhắn tin trên điện thoại.",
    "Cards show the basketball group chat: Linh: Game at 5 pm?": "Các thẻ cho thấy nhóm chat bóng rổ: Linh: Đấu lúc 5 giờ chiều nhé?",
    "Khoa: I’m in!": "Khoa: Tớ tham gia!",
    "Mopi: See you there!": "Mopi: Gặp nhau ở đó nhé!",
    "Close-up of Mopi checking his phone after class.": "Cận cảnh Mopi kiểm tra điện thoại sau giờ học.",
    "Cards say: 48 new messages, and Linh teasing: Finally!": "Các thẻ ghi: 48 tin nhắn mới, và Linh trêu: Cuối cùng cũng trả lời!",
    "Slowest reply ever 😂": "Trả lời chậm nhất quả đất 😂",
    "Mopi lies on his bed late at night, phone in hand.": "Mopi nằm trên giường lúc khuya, tay cầm điện thoại.",
    "Cards say: 12:50 am, still replying, missed shots at practice, and asleep in class.": "Các thẻ ghi: 12:50 sáng, vẫn đang trả lời, ném trượt khi tập luyện, và ngủ gật trong lớp.",
    "Mopi and a classmate with their teacher.": "Mopi và một bạn cùng lớp đứng cùng cô giáo.",
    "The teacher asks: Is anything wrong, Mopi?": "Cô giáo hỏi: Có chuyện gì không em, Mopi?",
    "Mopi says: No, cô.": "Mopi nói: Dạ không, cô ạ.",
    "What best explains what’s happening to Mopi?": "Điều nào giải thích đúng nhất chuyện đang xảy ra với Mopi?",
    "It’s just friendly teasing, so Mopi should reply faster and stop worrying.": "Chỉ là trêu đùa vui thôi, nên Mopi nên trả lời nhanh hơn và đừng lo nữa.",
    "His phone is the real problem, so his teacher should take it every day.": "Điện thoại mới là vấn đề thật, nên cô giáo nên thu nó mỗi ngày.",
    "His team helps, but always replying wears him out and silence hurts.": "Đội bóng giúp cậu, nhưng luôn phải trả lời làm cậu kiệt sức và im lặng gây hại.",
    "Small pressures can add up.": "Những áp lực nhỏ có thể dồn lại.",
    "Mopi is losing sleep, missing shots and falling asleep in class.": "Mopi đang mất ngủ, ném trượt và ngủ gật trong lớp.",
    "The pressure to always reply is affecting his real life.": "Áp lực phải luôn trả lời đang ảnh hưởng đến cuộc sống thật của cậu.",
    "Look again: would taking the phone fix it?": "Xem lại nhé: thu điện thoại có giải quyết được không?",
    "You spotted that something is wearing Mopi down.": "Bạn đã nhận ra có điều gì đó đang làm Mopi kiệt sức.",
    "But the chat is also how his team plans their games.": "Nhưng nhóm chat cũng là cách đội của cậu lên kế hoạch thi đấu.",
    "Taking the phone would cut him off without easing the pressure.": "Thu điện thoại sẽ cắt đứt cậu với đội mà không làm giảm áp lực.",
    "His basketball friends support Mopi, while the pressure to always reply and keeping it to himself are wearing him down.": "Bạn bè bóng rổ hỗ trợ Mopi, trong khi áp lực phải luôn trả lời và việc giữ kín trong lòng đang làm cậu kiệt sức.",
    "Zalo · Maths group": "Zalo · Nhóm toán", "Question 3: here’s how I solved it ✏️": "Bài 3: mình giải thế này ✏️", "TikTok, side by side": "Cùng lướt TikTok",
    "📍 Ho Chi Minh City": "📍 Thành phố Hồ Chí Minh", "Phones locked away all day, even at recess": "Điện thoại bị cất khóa cả ngày, kể cả giờ ra chơi",
    "Mẹ, why can’t we use phones at school?": "Mẹ ơi, sao tụi con không được dùng điện thoại ở trường?", "Mẹ": "Mẹ",
    "Phones are bad for kids. The school knows best.": "Điện thoại không tốt cho trẻ con. Nhà trường biết điều gì là tốt nhất.",
    "“So why is it only bad when I have it?”": "“Vậy tại sao nó chỉ xấu khi mình dùng?”", "📍 Hà Nội, Viet Nam": "📍 Hà Nội, Việt Nam",
    "Evening team game with classmates": "Chơi game theo đội với bạn cùng lớp buổi tối", "Khoa": "Khoa", "Good game! 🙌": "Chơi hay lắm! 🙌", "Nam": "Nam",
    "Nice teamwork!": "Phối hợp tốt lắm!", "Login streak: 120 days · rare reward": "Chuỗi đăng nhập: 120 ngày · phần thưởng hiếm", "Grandma": "Bà",
    "Dinner’s ready!": "Ăn cơm thôi!", "Two more minutes.": "Hai phút nữa thôi ạ.",
    "One more night like this and I’ll sell the computer.": "Thêm một tối như thế này nữa là bố bán máy tính.", "1:15 am · logged back in": "1:15 sáng · đã đăng nhập lại",
    "Basketball group": "Nhóm bóng rổ", "Linh": "Linh", "Game at 5 pm?": "Đấu lúc 5 giờ chiều nhé?", "I’m in!": "Tớ tham gia!", "See you there!": "Gặp nhau ở đó nhé!",
    "48 new messages": "48 tin nhắn mới", "Finally! Slowest reply ever 😂": "Cuối cùng cũng trả lời! Chậm nhất quả đất 😂",
    "12:50 am · still replying": "12:50 sáng · vẫn đang trả lời", "Missed easy shots": "Ném trượt những cú dễ", "Asleep in class": "Ngủ gật trong lớp",
    "Cô Hương": "Cô Hương", "Is anything wrong, Mopi?": "Có chuyện gì không em, Mopi?", "No, cô.": "Dạ không, cô ạ.",
}
LOCAL = {"vi": VI}
VO_QUOTES = {"posttest": {"story4": ["am_puck", 0.98]}}


# revision 1 (ID draft from the agreed story; needs review by the ID lead and the country team)
WEB_NOTES = {
    "school": "His classmates are his teammates in the game, where he practises teamwork and English.",
    "people": "His closest friends talk in the game, his grandmother calls him to dinner, and his father threatens to sell the computer.",
    "rules": "The only rule is his father’s threat, so Mopi logs back in when no one is watching.",
    "phone": "A 120-day login streak with rare rewards keeps pulling him back to the game.",
    "home": "At home, he eats at his desk instead of at the family table."
}
VALS_THOUGHTS = ["“I feel close to my friends when we play together.”", "“I feel bad when I miss dinner with my family.”"]
LOCAL.setdefault('vi', {}).update({
    "His classmates are his teammates in the game, where he practises teamwork and English.": "Các bạn cùng lớp là đồng đội của cậu ấy trong game, nơi cậu ấy rèn kỹ năng làm việc nhóm và tiếng Anh.",
    "His closest friends talk in the game, his grandmother calls him to dinner, and his father threatens to sell the computer.": "Những người bạn thân nhất trò chuyện trong game, bà gọi cậu ấy ăn tối, còn bố dọa sẽ bán máy tính.",
    "The only rule is his father’s threat, so Mopi logs back in when no one is watching.": "Quy định duy nhất là lời dọa của bố, nên Mopi lại đăng nhập khi không ai để ý.",
    "A 120-day login streak with rare rewards keeps pulling him back to the game.": "Chuỗi đăng nhập 120 ngày với phần thưởng hiếm cứ kéo cậu ấy quay lại game.",
    "At home, he eats at his desk instead of at the family table.": "Ở nhà, cậu ấy ăn ở bàn học thay vì ngồi ăn cùng cả nhà.",
    "“I feel close to my friends when we play together.”": "“Mình thấy gần gũi với bạn bè khi cả nhóm cùng chơi.”",
    "“I feel bad when I miss dinner with my family.”": "“Mình thấy áy náy khi bỏ bữa tối với gia đình.”"
})
