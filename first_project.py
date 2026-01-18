import random

# ---------- INTENTS ----------
intents = {
    "greeting": {
        "keywords": ["hi", "hello", "hey", "yo"],
        "responses": [
            "Hey there!",
            "Hi! What's up?",
            "Hello! 👋"
        ]
    },
    "mood": {
        "keywords": ["how", "are", "you"],
        "responses": [
            "I'm doing great — thanks for asking!",
            "Vibing as usual 😎",
            "Living the chatbot life."
        ]
    },
    "study": {
        "keywords": ["study", "exam", "school", "plan"],
        "responses": []
    },
    "goodbye": {
        "keywords": ["bye", "goodbye", "exit", "quit"],
        "responses": [
            "See you later!",
            "Bye! 👋",
            "Catch you soon!"
        ]
    }
}

# ---------- INTENT LOGIC ----------
def tokenize(text):
    return text.lower().split()

def score_intent(tokens, keywords):
    return sum(1 for word in tokens if word in keywords)

def get_best_intent(user_input):
    tokens = tokenize(user_input)
    best_intent = None
    highest_score = 0

    for intent, data in intents.items():
        score = score_intent(tokens, data["keywords"])
        if score > highest_score:
            highest_score = score
            best_intent = intent

    return best_intent, highest_score

# ---------- STUDY BOT STATE ----------
state = {
    "goal": None,
    "subject": None,
    "days_until_exam": None,
    "hours": None
}

def next_question(state):
    if state["goal"] is None:
        return "What’s your goal? (exam / homework / long-term study)"
    if state["subject"] is None:
        return "Which subject do you need help with?"
    if state["goal"] == "exam" and state["days_until_exam"] is None:
        return "How many days until your exam?"
    if state["hours"] is None:
        return "How many hours can you study per week?"
    return None

def process_input(state, user_input):
    user_input = user_input.lower().strip()

    if state["goal"] is None:
        if user_input in ["exam", "homework", "long-term study"]:
            state["goal"] = user_input
        else:
            return "Please choose: exam, homework, or long-term study."

    elif state["subject"] is None:
        state["subject"] = user_input

    elif state["goal"] == "exam" and state["days_until_exam"] is None:
        if user_input.isdigit():
            state["days_until_exam"] = int(user_input)
        else:
            return "Please enter a number of days."

    elif state["hours"] is None:
        if user_input.isdigit():
            state["hours"] = int(user_input)
        else:
            return "Please enter a number of hours."

    return None

def generate_plan(state):
    days = state["days_until_exam"] if state["goal"] == "exam" else 7
    hours_per_day = state["hours"] / max(days, 1)

    return (
        f"\n📚 STUDY PLAN 📚\n"
        f"Subject: {state['subject']}\n"
        f"Goal: {state['goal']}\n"
        f"Recommended study time: {hours_per_day:.1f} hours/day\n"
        f"Tip: Focus more on weak areas and review consistently.\n"
    )

# ---------- MAIN LOOP ----------
mode = "chat"

print("Chatbot: Hi! I can chat or help you build a study plan.")
print("Type 'quit' anytime to exit.\n")

while True:
    if mode == "chat":
        user_input = input("You: ")

        if user_input.lower() == "quit":
            print("Chatbot: Bye! 👋")
            break

        intent, score = get_best_intent(user_input)

        if intent == "study":
            mode = "study"
            print("StudyBot: Got it — let’s build your study plan.")
            continue

        if intent and score > 0:
            print("Chatbot:", random.choice(intents[intent]["responses"]))
        else:
            print("Chatbot: I’m not sure I understand 🤔")

    elif mode == "study":
        question = next_question(state)

        if question is None:
            print(generate_plan(state))
            break

        print("StudyBot:", question)
        user_input = input("You: ")

        if user_input.lower() == "quit":
            print("StudyBot: Good luck! 🍀")
            break

        error = process_input(state, user_input)
        if error:
            print("StudyBot:", error)
