"""Timor-Leste (m0/tl) content: stories, knowledge question, feedback and the lesson activities built on the story.
Source: agreed contextualized story table (Timor-Leste row). Story, question and feedback text are verbatim from the table.
The pre-test story has 3 slides (as agreed); lesson and post-test have 4. Lesson activity wording (rings notes, mark cards, plan
example), the overlay cards and the names Ana, Zito and Nelson are an ID adaptation of the Timor-Leste story; they need review by the
ID lead and the Timor-Leste country team.
Safeguarding: the post-test story shows grooming warning signs (gifts, moving to another app, secrecy). The story names no helpline; the
Timor-Leste team must add a localised help and referral note before release. Pictures reuse existing scenes and studio renders
(scenes.py). Tetun translations by Claude; native review needed."""

PRE_STORY = [
    "Tilo, 14, lives with her grandmother in [Same]. They share one phone on the cheapest data pack. Until the afternoon, Grandma uses it to call her children, including Tilo’s mother in [Dili]. After school, it’s Tilo’s turn.",
    "Back home, Grandma hands Tilo the phone. A message says their data is almost finished. Tilo goes to top up with the credit they saved, but the balance is too low. She checks the history: the credit went to a “You’ve won!” offer.",
    "“[Avó], what did you press?” Grandma shakes her head. “I don’t know, child.” There’s no one else Tilo can ask, and no data left to call her mother this week.",
]
PRE_ALT = [
    "Tilo sits at the kitchen table with the family phone. Cards show: 📍 Same, Timor-Leste, one phone on the cheapest data pack, Grandma’s calls until the afternoon, and after school, Tilo’s turn.",
    "Close-up of Tilo looking shocked at the phone. Cards show: Data almost finished, balance too low, and in the history: You’ve won! offer.",
    "Tilo and her grandmother in the kitchen. Tilo asks: Avó, what did you press? Grandma says: I don’t know, child. A card says: no data left to call Mum this week.",
]
PRE_IMG = {"s1": "pre_s1.png", "s2": "m0/th/pretest/img/s2.webp", "s3": "m0/id/pretest/img/s4.webp"}
PRE_K = {
    "question": "What best explains what’s happening to Tilo?",
    "options": [
        "It was only a few dollars of data, so Tilo should just let it go now.",
        "Grandma is the problem, so she should stop using the phone altogether.",
        "Grandma cares, but the scam cut Tilo off and no adult can help her.",
    ],
    "feedback": [
        ("Not quite", "A small loss can still hurt a lot.",
         "Losing the data cut Tilo off from her mother for the whole week. That is real harm, even if it started with one tap."),
        ("Almost", "Look again: would keeping Grandma off the phone fix it?",
         "You spotted the harm. But the scam fooled her grandmother; she didn’t cause it. Keeping her off the phone would cut her calls with her children, and Tilo would still have no adult who knows how to help."),
        ("That’s right!", "You saw how the pieces fit together.",
         "Good thinking. Her grandmother cares for Tilo, while the scam cut her off from her mother, and no adult nearby knows how to deal with it. Seeing this clearly is the first step to digital thriving."),
    ],
}

LESSON_STORY = [
    "Mopi, 15, lives in [Dili] with his parents, his grandmother and his little sister. The family shares one phone and buys prepaid data each week.",
    "The phone connects them. His father checks work messages, his sister downloads homework, and Mopi watches skills videos to train for his football team.",
    "One evening Mopi watches video after video. By the time he stops, the week’s data is almost gone.",
    "Next morning his sister can’t open her homework. “Who used all the data?” his father asks. Mopi looks at the floor.",
]
LESSON_ALT = [
    "Mopi stands with his family in the living room. Cards show: 📍 Dili, Timor-Leste, one family phone, and prepaid data each week.",
    "Mopi watches a football skills video on the phone outside. Cards show: Dad: work messages, sister: homework download, Mopi: skills videos.",
    "Mopi lies on his bed in the evening, watching video after video. A card says: Data left: 5%.",
    "In the living room, Mopi sits on the sofa with the phone while his parents look on. His sister says: My homework won’t open! His father asks: Who used all the data?",
]
LESSON_IMG = {"st1": "m0/th/lesson/img/st1.webp", "st2": "lesson_st2.png", "st3": "m0/th/lesson/img/st3.webp", "st4": "lesson_st4.png",
              "st5": "m0/th/lesson/img/st5.webp"}
RINGS_MOPI = {
    "me": "In Mopi’s case, skills videos help him train, but one evening of watching uses up what the family needs.",
    "people": "In Mopi’s case, his father needs work messages, his sister needs her homework, and they all share one phone.",
    "places": "In Mopi’s case, home is where the one family phone is shared, so everyone’s needs meet there.",
    "platforms": "In Mopi’s case, one video leads to the next, and the week’s prepaid data runs out.",
    "rules": "In Mopi’s case, the family buys data each week, but no one has agreed how to share it.",
}
MARK_CARDS = [
    ("Football skills videos for training", "star"), ("Dad’s work messages on the phone", "star"), ("Sister downloading her homework", "star"),
    ("Video after video in one evening", "bang"), ("The week’s data almost gone", "bang"), ("Sister can’t open her homework", "bang"),
]
PLAN_MOPI_PH = "e.g. Agree with the family how much data I can use each day"

POST_STORY = [
    "Mopi, 14, lives in [Baucau] with his mother, who sells at the market. In the evenings he plays an online game with his classmates.",
    "An older player he met in the game starts sending him game credits and praising his skills.",
    "The player asks Mopi to move to another app and keep their chats “between us.” Mopi feels uneasy and stops playing with his classmates.",
    "His mother asks why he looks worried. “It’s nothing, Mama,” Mopi says. He’s afraid she’ll take his phone away for a month.",
]
POST_ALT = [
    "Mopi smiles, gaming with headphones on. Cards show: 📍 Baucau, and the class squad with Zito and Nelson: Nice one, Mopi!",
    "Mopi smiles at his phone. Cards show messages from an older player: Here are 500 credits for you, and You’re the best player I know.",
    "Close-up of Mopi looking uneasy. Cards show the older player: Let’s talk on another app. Keep it between us. A card says: Class squad invite: no reply.",
    "Mopi sits on the sofa with his phone while his mother leans over. She asks: Why do you look worried? Mopi says: It’s nothing, Mama.",
]
POST_IMG = {"s1": "m0/id/posttest/img/s1.webp", "s2": "post_s2.png", "s3": "post_s3.png", "s4": "m0/th/lesson/img/st4.webp"}
POST_K = {
    "question": "What best explains what’s happening to Mopi?",
    "options": [
        "The player is only being generous, so Mopi has nothing to worry about.",
        "Online games are the real problem, so Mopi should stop playing them now.",
        "Classmates help, but the player is a warning sign and secrecy is risky.",
    ],
    "feedback": [
        ("Not quite", "Generous doesn’t always mean safe.",
         "Gifts, moving to another app and keeping chats secret are warning signs. Mopi’s uneasy feeling is telling him something is wrong."),
        ("Almost", "Look again: would quitting the game fix it?",
         "You spotted the risk. But the game is also where Mopi plays with his classmates. Quitting would take that away, and he’d still be keeping the secret."),
        ("That’s right!", "You saw how the pieces fit together.",
         "Good thinking. Playing with his classmates supports Mopi, while the player’s requests are warning signs, and keeping them secret puts him at risk. Seeing this clearly is the first step to digital thriving."),
    ],
}

PRE_OV = r'''[
    ov => { ov.appendChild(D(txt("div", "tagname", "left:430px;top:60px", "📍 Same, Timor-Leste"), .1));
            IDC(ov, 1240, 60, 620, .3, [{ icon: "📱", msg: "One phone · cheapest data pack", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { icon: "👵", who: "Grandma", msg: "Calls until the afternoon", bg: "#F4F4F4" },
                                        { icon: "🎒", msg: "After school: Tilo’s turn", bg: "#ECFAF7" }]); },
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "📶", msg: "Data almost finished", bg: "#F4F4F4" }, { icon: "💳", msg: "Balance too low", bg: "#FFEBEE", fg: "#C62828" },
                                      { icon: "🎁", who: "History", msg: "“You’ve won!” offer", big: 1, bg: "#FFEBEE", fg: "#C62828" }]),
    ov => { IDC(ov, 1240, 60, 620, .3, [{ av: "av_tilo", who: "Tilo", msg: "Avó, what did you press?", bg: "#E3F7FD" }]);
            IDC(ov, 1240, 290, 620, 1.6, [{ icon: "👵", who: "Grandma", msg: "I don’t know, child.", bg: "#F0E5F4" }, { icon: "📵", msg: "No data left to call Mum this week", bg: "#FFEBEE", fg: "#C62828" }]); }
  ]'''
LESSON_OV = r'''[
    ov => { ov.appendChild(D(txt("div", "tagname", "left:430px;top:60px", "📍 Dili, Timor-Leste"), .1));
            IDC(ov, 1260, 60, 600, .4, [{ icon: "📱", msg: "One family phone", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { icon: "📶", msg: "Prepaid data each week", bg: "#ECFAF7" }]); },
    ov => IDC(ov, 1260, 60, 600, .2, [{ icon: "👨", who: "Dad", msg: "Work messages", bg: "#F4F4F4" }, { icon: "👧", who: "Sister", msg: "Homework download", bg: "#F4F4F4" },
                                      { icon: "⚽", who: "Mopi", msg: "Skills videos", bg: "#E3F7FD" }]),
    ov => IDC(ov, 1260, 60, 600, .3, [{ icon: "▶", msg: "Video after video", bg: "#F4F4F4" }, { icon: "📶", msg: "Data left: 5%", big: 1, bg: "#FFEBEE", fg: "#C62828" }]),
    ov => { IDC(ov, 1260, 60, 600, .3, [{ icon: "👧", who: "Sister", msg: "My homework won’t open!", bg: "#F4F4F4" }]);
            IDC(ov, 1260, 290, 600, 1.6, [{ icon: "👨", who: "Dad", msg: "Who used all the data?", bg: "#F0E5F4" }]); },
    () => {}
  ]'''
POST_OV = r'''[
    ov => { ov.appendChild(D(txt("div", "tagname", "left:430px;top:60px", "📍 Baucau"), .1));
            IDC(ov, 1240, 60, 620, .3, [{ icon: "🎮", msg: "Class squad", big: 1, bg: "#F0E5F4", fg: "var(--P)" }, { av: "av_shone", who: "Zito", msg: "Nice one, Mopi!" },
                                        { av: "av_bank2", who: "Nelson", msg: "Again tomorrow?" }]); },
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "👤", who: "Older player", msg: "Here are 500 credits for you 🎁", bg: "#F4F4F4" },
                                      { icon: "👤", who: "Older player", msg: "You’re the best player I know.", bg: "#F4F4F4" }]),
    ov => IDC(ov, 1240, 60, 620, .2, [{ icon: "👤", who: "Older player", msg: "Let’s talk on another app. Keep it between us.", big: 1, bg: "#FFEBEE", fg: "#C62828" },
                                      { icon: "🎮", msg: "Class squad invite: no reply", bg: "#F4F4F4" }]),
    ov => { IDC(ov, 1240, 60, 620, .3, [{ icon: "👩", who: "Mama", msg: "Why do you look worried?", bg: "#F0E5F4" }]);
            IDC(ov, 1240, 290, 620, 1.6, [{ av: "mopi", who: "Mopi", msg: "It’s nothing, Mama.", bg: "#E3F7FD" }]); }
  ]'''

COUNTRY = "Timor-Leste"
COUNTRY_L = {"tet": "Timor-Leste"}
TET = {
    "Tilo, 14, lives with her grandmother in [Same].": "Tilo, tinan 14, hela ho nia avó iha [Same].",
    "They share one phone on the cheapest data pack.": "Sira fahe telefone ida ho pakote dadus ne'ebé baratu liu.",
    "Until the afternoon, Grandma uses it to call her children, including Tilo’s mother in [Dili].": "To'o lokraik, Avó uza telefone atu bolu nia oan sira, inklui Tilo nia inan iha [Dili].",
    "After school, it’s Tilo’s turn.": "Hafoin eskola, Tilo nia vez.",
    "Back home, Grandma hands Tilo the phone.": "Fila ba uma, Avó entrega telefone ba Tilo.",
    "A message says their data is almost finished.": "Mensajen ida dehan katak sira-nia dadus besik hotu.",
    "Tilo goes to top up with the credit they saved, but the balance is too low.": "Tilo bá atu sosa pulsa ho osan ne'ebé sira rai, maibé saldu ki'ik liu.",
    "She checks the history: the credit went to a “You’ve won!” offer.": "Nia haree istóriku: pulsa bá ona ba oferta “Ita manán ona!”.",
    "She checks the history: the credit went to a “You’ve won!”": "Nia haree istóriku: pulsa bá ona ba “Ita manán ona!”",
    "“Who used all the data?”": "“Sé mak uza dadus hotu?”", "his father asks.": "nia aman husu.",
    "“[Avó], what did you press?”": "“[Avó], ita hanehan saida?”",
    "Grandma shakes her head.": "Avó hakruuk ulun.",
    "“I don’t know, child.”": "“Ha'u la hatene, oan.”",
    "There’s no one else Tilo can ask, and no data left to call her mother this week.": "La iha ema seluk ne'ebé Tilo bele husu, no la iha dadus ona atu bolu nia inan semana ne'e.",
    "Tilo sits at the kitchen table with the family phone.": "Tilo tuur iha meza dapur ho telefone família nian.",
    "Cards show: 📍 Same, Timor-Leste, one phone on the cheapest data pack, Grandma’s calls until the afternoon, and after school, Tilo’s turn.": "Kartaun hatudu: 📍 Same, Timor-Leste, telefone ida ho pakote dadus baratu liu, Avó nia telefone to'o lokraik, no hafoin eskola, Tilo nia vez.",
    "Close-up of Tilo looking shocked at the phone.": "Imajen besik husi Tilo ne'ebé hakfodak haree telefone.",
    "Cards show: Data almost finished, balance too low, and in the history: You’ve won!": "Kartaun hatudu: Dadus besik hotu, saldu ki'ik liu, no iha istóriku: Ita manán ona!",
    "offer.": "oferta.",
    "Tilo and her grandmother in the kitchen.": "Tilo no nia avó iha dapur.",
    "Tilo asks: Avó, what did you press?": "Tilo husu: Avó, ita hanehan saida?",
    "Grandma says: I don’t know, child.": "Avó dehan: Ha'u la hatene, oan.",
    "A card says: no data left to call Mum this week.": "Kartaun ida dehan: la iha dadus ona atu bolu Mamá semana ne'e.",
    "What best explains what’s happening to Tilo?": "Saida mak esplika di'ak liu buat ne'ebé akontese ba Tilo?",
    "It was only a few dollars of data, so Tilo should just let it go now.": "Ne'e dolar balun de'it ba dadus, entaun Tilo tenke husik de'it agora.",
    "Grandma is the problem, so she should stop using the phone altogether.": "Avó mak problema, entaun nia tenke para uza telefone kompletamente.",
    "Grandma cares, but the scam cut Tilo off and no adult can help her.": "Avó hadomi, maibé fraude ne'e kotu Tilo no la iha adultu ida bele ajuda.",
    "A small loss can still hurt a lot.": "Lakon ki'ik mós bele hamoras barak.",
    "Losing the data cut Tilo off from her mother for the whole week.": "Lakon dadus kotu Tilo husi nia inan durante semana tomak.",
    "That is real harm, even if it started with one tap.": "Ne'e estragu loloos, maski hahú ho hanehan dala ida de'it.",
    "Look again: would keeping Grandma off the phone fix it?": "Haree fali: bandu Avó atu la uza telefone sei rezolve ka lae?",
    "You spotted the harm.": "Ita hatene ona estragu ne'e.",
    "But the scam fooled her grandmother; she didn’t cause it.": "Maibé fraude ne'e mak bosok nia avó; nia la mak kauza.",
    "Keeping her off the phone would cut her calls with her children, and Tilo would still have no adult who knows how to help.": "Bandu nia atu la uza telefone sei kotu nia telefone ho nia oan sira, no Tilo sei la iha nafatin adultu ida ne'ebé hatene oinsá atu ajuda.",
    "Her grandmother cares for Tilo, while the scam cut her off from her mother, and no adult nearby knows how to deal with it.": "Nia avó tau matan ba Tilo, maibé fraude kotu nia husi nia inan, no la iha adultu ida besik ne'ebé hatene oinsá atu trata ida-ne'e.",
    "Mopi, 15, lives in [Dili] with his parents, his grandmother and his little sister.": "Mopi, tinan 15, hela iha [Dili] ho nia inan-aman, nia avó no nia alin feto.",
    "The family shares one phone and buys prepaid data each week.": "Família fahe telefone ida no sosa dadus pré-pagu kada semana.",
    "The phone connects them.": "Telefone liga sira.",
    "His father checks work messages, his sister downloads homework, and Mopi watches skills videos to train for his football team.": "Nia aman haree mensajen servisu, nia alin download TPC, no Mopi haree vídeu abilidade atu treinu ba nia ekipa futeból.",
    "One evening Mopi watches video after video.": "Lokraik ida Mopi haree vídeu ida tuir ida.",
    "By the time he stops, the week’s data is almost gone.": "Bainhira nia para, semana nia dadus besik hotu ona.",
    "Next morning his sister can’t open her homework.": "Dadersan tuir mai nia alin la bele loke nia TPC.",
    "“Who used all the data?” his father asks.": "“Sé mak uza dadus hotu?” nia aman husu.",
    "Mopi looks at the floor.": "Mopi haree ba rai.",
    "Mopi stands with his family in the living room.": "Mopi hamriik ho nia família iha sala.",
    "Cards show: 📍 Dili, Timor-Leste, one family phone, and prepaid data each week.": "Kartaun hatudu: 📍 Dili, Timor-Leste, telefone família ida, no dadus pré-pagu kada semana.",
    "Mopi watches a football skills video on the phone outside.": "Mopi haree vídeu abilidade futeból iha telefone iha li'ur.",
    "Cards show: Dad: work messages, sister: homework download, Mopi: skills videos.": "Kartaun hatudu: Papá: mensajen servisu, alin: download TPC, Mopi: vídeu abilidade.",
    "Mopi lies on his bed in the evening, watching video after video.": "Mopi toba iha nia kama iha lokraik, haree vídeu ida tuir ida.",
    "A card says: Data left: 5%.": "Kartaun ida dehan: Dadus sobra: 5%.",
    "In the living room, Mopi sits on the sofa with the phone while his parents look on.": "Iha sala, Mopi tuur iha sofá ho telefone no nia inan-aman haree hela.",
    "His sister says: My homework won’t open!": "Nia alin dehan: Ha'u-nia TPC la loke!",
    "His father asks: Who used all the data?": "Nia aman husu: Sé mak uza dadus hotu?",
    "In Mopi’s case, skills videos help him train, but one evening of watching uses up what the family needs.": "Ba Mopi, vídeu abilidade ajuda nia treinu, maibé haree lokraik ida de'it gasta buat ne'ebé família presiza.",
    "In Mopi’s case, his father needs work messages, his sister needs her homework, and they all share one phone.": "Ba Mopi, nia aman presiza mensajen servisu, nia alin presiza nia TPC, no sira hotu fahe telefone ida.",
    "In Mopi’s case, home is where the one family phone is shared, so everyone’s needs meet there.": "Ba Mopi, uma mak fatin ne'ebé sira fahe telefone família ida, entaun ema hotu nia nesesidade hasoru malu iha ne'ebá.",
    "In Mopi’s case, one video leads to the next, and the week’s prepaid data runs out.": "Ba Mopi, vídeu ida lori ba vídeu seluk, no semana nia dadus pré-pagu hotu.",
    "In Mopi’s case, the family buys data each week, but no one has agreed how to share it.": "Ba Mopi, família sosa dadus kada semana, maibé ema ida seidauk konkorda oinsá atu fahe.",
    "Football skills videos for training": "Vídeu abilidade futeból ba treinu", "Dad’s work messages on the phone": "Papá nia mensajen servisu iha telefone",
    "Sister downloading her homework": "Alin download nia TPC", "Video after video in one evening": "Vídeu ida tuir ida iha lokraik ida",
    "The week’s data almost gone": "Semana nia dadus besik hotu", "Sister can’t open her homework": "Alin la bele loke nia TPC",
    "e.g. Agree with the family how much data I can use each day": "ezemplu: Konkorda ho família dadus hira mak ha'u bele uza loron-loron",
    "Mopi, 14, lives in [Baucau] with his mother, who sells at the market.": "Mopi, tinan 14, hela iha [Baucau] ho nia inan, ne'ebé fa'an iha merkadu.",
    "In the evenings he plays an online game with his classmates.": "Iha lokraik nia halimar jogu online ho nia kolega eskola sira.",
    "An older player he met in the game starts sending him game credits and praising his skills.": "Jogadór ida ne'ebé boot liu, ne'ebé nia hasoru iha jogu, hahú haruka krédito jogu no hahi'i nia abilidade.",
    "The player asks Mopi to move to another app and keep their chats “between us.”": "Jogadór ne'e husu Mopi atu muda ba aplikasaun seluk no rai sira-nia chat “ita na'in rua de'it”.",
    "Mopi feels uneasy and stops playing with his classmates.": "Mopi sente la kmaan no para halimar ho nia kolega eskola sira.",
    "His mother asks why he looks worried.": "Nia inan husu tanba sá nia hatudu preokupadu.",
    "“It’s nothing, Mama,” Mopi says.": "“La iha buat ida, Mamá,” Mopi dehan.",
    "He’s afraid she’ll take his phone away for a month.": "Nia ta'uk katak nia inan sei foti nia telefone durante fulan ida.",
    "Mopi smiles, gaming with headphones on.": "Mopi hamnasa, halimar jogu ho auskultadór.",
    "Cards show: 📍 Baucau, and the class squad with Zito and Nelson: Nice one, Mopi!": "Kartaun hatudu: 📍 Baucau, no ekipa klase ho Zito no Nelson: Di'ak loos, Mopi!",
    "Mopi smiles at his phone.": "Mopi hamnasa haree nia telefone.",
    "Cards show messages from an older player: Here are 500 credits for you, and You’re the best player I know.": "Kartaun hatudu mensajen husi jogadór boot liu: Krédito 500 ba ó, no Ó mak jogadór di'ak liu ne'ebé ha'u koñese.",
    "Close-up of Mopi looking uneasy.": "Imajen besik husi Mopi ne'ebé sente la kmaan.",
    "Cards show the older player: Let’s talk on another app.": "Kartaun hatudu jogadór boot liu: Mai ita koalia iha aplikasaun seluk.",
    "Keep it between us.": "Rai ita na'in rua de'it.",
    "A card says: Class squad invite: no reply.": "Kartaun ida dehan: Konvite ekipa klase: la hatán.",
    "Mopi sits on the sofa with his phone while his mother leans over.": "Mopi tuur iha sofá ho nia telefone no nia inan hakruuk mai.",
    "She asks: Why do you look worried?": "Nia husu: Tanba sá ó hatudu preokupadu?",
    "Mopi says: It’s nothing, Mama.": "Mopi dehan: La iha buat ida, Mamá.",
    "What best explains what’s happening to Mopi?": "Saida mak esplika di'ak liu buat ne'ebé akontese ba Mopi?",
    "The player is only being generous, so Mopi has nothing to worry about.": "Jogadór ne'e jenerozu de'it, entaun Mopi la iha buat ida atu preokupa.",
    "Online games are the real problem, so Mopi should stop playing them now.": "Jogu online mak problema loloos, entaun Mopi tenke para halimar agora.",
    "Classmates help, but the player is a warning sign and secrecy is risky.": "Kolega sira ajuda, maibé jogadór ne'e sinál alerta no segredu iha risku.",
    "Generous doesn’t always mean safe.": "Jenerozu la signifika sempre seguru.",
    "Gifts, moving to another app and keeping chats secret are warning signs.": "Prezente, muda ba aplikasaun seluk no rai chat segredu mak sinál alerta.",
    "Mopi’s uneasy feeling is telling him something is wrong.": "Mopi nia sentimentu la kmaan dehan ba nia katak buat ruma la loos.",
    "Look again: would quitting the game fix it?": "Haree fali: para jogu sei rezolve ka lae?",
    "You spotted the risk.": "Ita hatene ona risku ne'e.",
    "But the game is also where Mopi plays with his classmates.": "Maibé jogu mós fatin ne'ebé Mopi halimar ho nia kolega eskola sira.",
    "Quitting would take that away, and he’d still be keeping the secret.": "Para sei hasai ida-ne'e, no nia sei rai nafatin segredu ne'e.",
    "Playing with his classmates supports Mopi, while the player’s requests are warning signs, and keeping them secret puts him at risk.": "Halimar ho nia kolega eskola sira apoia Mopi, maibé jogadór nia pedidu mak sinál alerta, no rai sira segredu tau nia iha risku.",
    "📍 Same, Timor-Leste": "📍 Same, Timor-Leste", "One phone · cheapest data pack": "Telefone ida · pakote dadus baratu liu", "Grandma": "Avó",
    "Calls until the afternoon": "Telefone to'o lokraik", "After school: Tilo’s turn": "Hafoin eskola: Tilo nia vez", "Data almost finished": "Dadus besik hotu",
    "Balance too low": "Saldu ki'ik liu", "History": "Istóriku", "“You’ve won!” offer": "Oferta “Ita manán ona!”", "Avó, what did you press?": "Avó, ita hanehan saida?",
    "I don’t know, child.": "Ha'u la hatene, oan.", "No data left to call Mum this week": "La iha dadus ona atu bolu Mamá semana ne'e",
    "📍 Dili, Timor-Leste": "📍 Dili, Timor-Leste", "One family phone": "Telefone família ida", "Prepaid data each week": "Dadus pré-pagu kada semana",
    "Work messages": "Mensajen servisu", "Sister": "Alin", "Homework download": "Download TPC", "Skills videos": "Vídeu abilidade", "Video after video": "Vídeu ida tuir ida",
    "Data left: 5%": "Dadus sobra: 5%", "My homework won’t open!": "Ha'u-nia TPC la loke!", "Who used all the data?": "Sé mak uza dadus hotu?",
    "📍 Baucau": "📍 Baucau", "Class squad": "Ekipa klase", "Zito": "Zito", "Nice one, Mopi!": "Di'ak loos, Mopi!", "Nelson": "Nelson", "Again tomorrow?": "Aban tan?",
    "Older player": "Jogadór boot liu", "Here are 500 credits for you 🎁": "Krédito 500 ba ó 🎁", "You’re the best player I know.": "Ó mak jogadór di'ak liu ne'ebé ha'u koñese.",
    "Let’s talk on another app. Keep it between us.": "Mai ita koalia iha aplikasaun seluk. Rai ita na'in rua de'it.", "Class squad invite: no reply": "Konvite ekipa klase: la hatán",
    "Mama": "Mamá", "Why do you look worried?": "Tanba sá ó hatudu preokupadu?", "It’s nothing, Mama.": "La iha buat ida, Mamá.",
}
LOCAL = {"tet": TET}
VO_QUOTES = {"posttest": {"story4": ["am_puck", 0.98]}}


# revision 1 (ID draft from the agreed story; needs review by the ID lead and the country team)
WEB_NOTES = {
    "school": "His sister needs the phone to download her homework.",
    "people": "His father checks work messages, his sister does homework, and they all share one phone.",
    "rules": "The family buys data each week, but no one has agreed how to share it.",
    "phone": "Skills videos help him train for football, but one video leads to the next.",
    "home": "At home, one phone and one week of data have to cover everyone."
}
VALS_THOUGHTS = ["“I feel strong when I train with skills videos.”", "“I feel bad when the data runs out.”"]
LOCAL.setdefault('tet', {}).update({
    "His sister needs the phone to download her homework.": "Nia maun-feto presiza telefone hodi download nia TPC.",
    "His father checks work messages, his sister does homework, and they all share one phone.": "Nia aman haree mensajen servisu, nia maun-feto halo TPC, no sira hotu fahe telefone ida de'it.",
    "The family buys data each week, but no one has agreed how to share it.": "Família sosa dadus kada semana, maibé la iha ema ida mak konkorda oinsá atu fahe.",
    "Skills videos help him train for football, but one video leads to the next.": "Vídeu abilidade sira ajuda nia treina ba futeból, maibé vídeu ida lori ba vídeu seluk.",
    "At home, one phone and one week of data have to cover everyone.": "Iha uma, telefone ida no dadus ba semana ida tenke to'o ba ema hotu.",
    "“I feel strong when I train with skills videos.”": "“Ha'u sente forte bainhira ha'u treina ho vídeu abilidade.”",
    "“I feel bad when the data runs out.”": "“Ha'u sente la di'ak bainhira dadus hotu.”"
})
