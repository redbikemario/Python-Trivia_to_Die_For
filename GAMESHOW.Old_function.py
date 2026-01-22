import time

import random

QUESTIONS_ALREADY_ASKED = []

TOTAL_WAR = 3
TOTAL_QUESTIONS = 9

QUESTIONS = [
    "Who is the founder of the Gameshow?",
    "What is the Pythagorian Theorum?",
    "When did the Battle of 1066 take place?",
    "Who is Jean dean Fromague?",
    "What is the Creator's (my) middle name?",
    "Who was the son of Henry the VIIth?",
    "Which of these Pokémon is not real?",
    "What is the best material in Minecraft Bedrock edition for tools?",
    "If all triangles were squares and all squares were triagles but shapes didn't exist and 3 triangles and 4 squares entered a bar"
    "but they all ordered a beer except for one triangle and one square who ordered a martinin how much money was spent? ",
    "What is the ending to this video-games Title, 'Cuphead: don't ........' ",
    "What series celebrated it's 40 Year anniversary in 2025?",
    "What was the first video game?",
    "LET'S GO GAMBLING!...",
    "Where was the atomic bomb reaction discovered?",
    "Explain your experience with this gameshow in one word!",
]

QUESTION_ANSWERS = [
    "Luca Simionescu",
    "A2 + B2 = C2",
    "1066 ",
    "Artful from hit Roblox Game Die of Death ",
    "He doesn't have one ",
    "Henry ",
    "Quaxer ",
    "Netherite ",
    "£0.00 ",
    "Deal with the Devil ",
    "Super Mario Bros. ",
    "Pong ",
    "I CAN'T STOP WINNING! ",
    "A Squash court ",
    "Fun! ",
]

WRONG_QUESTION_ANSWER_1 = [
    "Jester Justin Kablowie",
    "2A + 2B = 2C",
    "The 11th Century ",
    "17th Century French Comedian ",
    "Nathaniel ",
    "Edward ",
    "Chi-yu ",
    "Enderite ",
    "£O.OO ",
    "Mess with the Script ",
    "Super Wario Bros. ",
    "Ping ",
    "777 ",
    "U.S.A. testing facility 05 ",
    "Meh ",
]

WRONG_QUESTION_ANSWER_2 = [
    "Luca Simonescu",
    "A + B = C",
    "Hastings ",
    "18th Century Failed French Comedian ",
    "Gabriel ",
    "Mary ",
    "Tinkaton ",
    "Overworldite ",
    "£12.54 ",
    "Dine with the Devil ",
    "Pokémon ",
    "Donkey Kong ",
    "AWWW DANGIT ",
    "Australian testing facility 05 ",
    "Anger ",
]

WRONG_QUESTION_ANSWER_3 = [
    "The Jovial Junkler",
    "A2 = B2 + C2",
    "1065 ",
    "Artless from hit Roblox Game Live of Life ",
    "Andrei ",
    "Henrq",
    "Pachirisu ",
    "Bedrock ",
    "$12.54 ",
    "Run with a Gun ",
    "Pokérmon ",
    "Bomberman ",
    "BET IT ALL ON BLACK! ",
    "A Table Tennis Tournament in Australia ",
    "BEST EXPERIENCE EVER!!!!!! ",
]

WRONG_ANSWER_RESPONSES = [
    "Nope, ya got it wrong! NO POINTS!",
    "Whatever you just said, I have NO IDEA!!! HAHAHA... It wasn't right though, NO POINTS!!!",
    "WOW, Even I knew the answer to that one. Disappointing.",
]

question_number = 0

total_answeredD = 0

answered_correct = 0

difficulty = "easy"

panswer1 = "blank"
panswer2 = "blank"
panswer3 = "blank"
panswer4 = "blank"

name = "blank"

question = "blank"

answer = "blank"

correct_answer = "BLANK"

ran_num = 0

question_number_for_presentation = 0


def greet_and_meet():
    global name
    print(
        "W-W-WELCOME TO THE 596th game of TRIVIA TO DIE FOR! I'll be your Host, JESTER JUSTIN KABLOWIE, the 2nd ever to HOST this amazing SHOW!"
    )
    time.sleep(1)
    name = input("WELL, CONTESTANT! WWWHAT'S YOUR NAME?.   ")
    print(
        f"WOWIE, WHAT AN AMAZING (and hopefully real) NAME! BUT BEFORE WE BEGIN, WHAT DIFFICULTY DO YOU WANT?"
    )
    time.sleep(0.5)

    difficulty = input(
        f"Well, {name}, do you want difficulty 1 (easy), 2 (normal), or 3 (insane)?!?     "
    )

    if difficulty == "1":
        difficulty = "easy"
        print(difficulty)
    elif difficulty == "2":
        difficulty == "normal"
        print(difficulty)
    elif difficulty == "3":
        difficulty = "insane"
        print(difficulty)
    else:
        print(
            "WoW, I did NOT hear You! Clearly you should just go on 'normal' difficulty!"
        )
        difficulty = "normal"

    print(
        f"Now that that's over... COME ON UP, {str.upper(name)}, ARE YOU READY FOOOOOOOOOOR..."
    )
    time.sleep(2)


def ask_question():
    global QUESTION_NUMBER

    global question_number_for_presentation

    QUESTION_NUMBER = random.randint(0, TOTAL_QUESTIONS - 1)

    if len(QUESTIONS_ALREADY_ASKED) == TOTAL_QUESTIONS:
        QUESTIONS_ALREADY_ASKED.clear()

    while QUESTIONS_ALREADY_ASKED.count(QUESTION_NUMBER) != 0:
        QUESTION_NUMBER = random.randint(0, TOTAL_QUESTIONS - 1)

    QUESTIONS_ALREADY_ASKED.append(QUESTION_NUMBER)

    question_number_for_presentation = question_number_for_presentation + 1

    print(f"QUESTION {question_number_for_presentation}:")

    question = QUESTIONS[QUESTION_NUMBER]
    print(question)

    ran_num = random.randint(0, 3)

    global panswer1
    global panswer2
    global panswer3
    global panswer4
    global correct_answer

    if ran_num == 0:
        PANSWER1 = QUESTION_ANSWERS[QUESTION_NUMBER]
        PANSWER2 = WRONG_QUESTION_ANSWER_1[QUESTION_NUMBER]
        PANSWER3 = WRONG_QUESTION_ANSWER_2[QUESTION_NUMBER]
        PANSWER4 = WRONG_QUESTION_ANSWER_3[QUESTION_NUMBER]
        CORRECT_ANSWER = "A"

    elif ran_num == 1:
        PANSWER1 = WRONG_QUESTION_ANSWER_1[QUESTION_NUMBER]
        PANSWER2 = QUESTION_ANSWERS[QUESTION_NUMBER]
        PANSWER3 = WRONG_QUESTION_ANSWER_2[QUESTION_NUMBER]
        PANSWER4 = WRONG_QUESTION_ANSWER_3[QUESTION_NUMBER]
        CORRECT_ANSWER = "B"

    elif ran_num == 2:
        PANSWER1 = WRONG_QUESTION_ANSWER_1[QUESTION_NUMBER]
        PANSWER2 = WRONG_QUESTION_ANSWER_2[QUESTION_NUMBER]
        PANSWER3 = QUESTION_ANSWERS[QUESTION_NUMBER]
        PANSWER4 = WRONG_QUESTION_ANSWER_3[QUESTION_NUMBER]
        CORRECT_ANSWER = "C"

    elif ran_num == 3:
        PANSWER1 = WRONG_QUESTION_ANSWER_1[QUESTION_NUMBER]
        PANSWER2 = WRONG_QUESTION_ANSWER_2[QUESTION_NUMBER]
        PANSWER3 = WRONG_QUESTION_ANSWER_3[QUESTION_NUMBER]
        PANSWER4 = QUESTION_ANSWERS[QUESTION_NUMBER]
        CORRECT_ANSWER = "D"

    print(f"Is it A) {PANSWER1}, B) {PANSWER2}, C) {PANSWER3}, or D) {PANSWER4}?")

    ANSWER = input(f"Whaddya Reckon, {name}? Time's Ticking!   ")

    global answered_correct

    time.sleep(1)

    if ANSWER == CORRECT_ANSWER:

        print("Nice One!")

        answered_correct = +1

    else:
        print(WRONG_ANSWER_RESPONSES[random.randint(0, TOTAL_WAR - 1)])


def temp_completion():
    print(
        f"WELL, SHOWS OVER! THANKS FOR PLAYING. I AM YOUR HOST, and that was our contestant, {name}!!!"
    )
    print(
        "IN LATER SHOWINGS, WE WILL ADD: STREAKS!(BONUSES FOR 3,5, and 10 streaks!), MORE QUESTIONS, A TIMER FOR TENSION! and even... EXISTENTIALISM!!!... ???"
    )


def break_line():
    print(" ")


break_line
greet_and_meet()
break_line()
while answered_correct < 15:
    ask_question()
    if answered_correct == 0:
        print("Make sure to enter the letter as CAPITALIZED on your tablet!")
        print(
            "If you are inputting it wrong, make sure you always enter either a, b, c or d!"
        )
    break_line()

temp_completion()
