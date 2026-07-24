"""
CodeAlpha Python Internship - Task 4: Basic Chatbot
A simple rule-based chatbot that responds to predefined user inputs.

Concepts used: if-elif, functions, loops, input/output.
"""

import random

# Predefined intents and their possible responses
RESPONSES = {
    "greeting": ["Hi!", "Hello there!", "Hey! Good to see you."],
    "how_are_you": ["I'm fine, thanks! How about you?", "Doing great, thanks for asking!"],
    "name": ["I'm CodeBot, your friendly assistant!", "You can call me CodeBot."],
    "thanks": ["You're welcome!", "No problem at all!", "Anytime!"],
    "bye": ["Goodbye!", "See you later!", "Bye! Take care."],
    "unknown": [
        "I'm not sure I understand. Could you rephrase that?",
        "Sorry, I didn't get that. Try asking something else!",
        "Hmm, I don't have an answer for that yet.",
    ],
}

# Keywords mapped to intents
INTENT_KEYWORDS = {
    "greeting": ["hello", "hi", "hey", "good morning", "good evening"],
    "how_are_you": ["how are you", "how're you", "how are things"],
    "name": ["your name", "who are you"],
    "thanks": ["thank you", "thanks", "thx"],
    "bye": ["bye", "goodbye", "see you", "exit", "quit"],
}


def get_intent(user_input):
    """Match user input against known keywords to determine intent."""
    user_input = user_input.lower().strip()
    for intent, keywords in INTENT_KEYWORDS.items():
        for keyword in keywords:
            if keyword in user_input:
                return intent
    return "unknown"


def get_response(intent):
    return random.choice(RESPONSES[intent])


def chat():
    print("=" * 40)
    print("   Hi! I'm CodeBot. Let's chat!")
    print("   (type 'bye' or 'quit' to exit)")
    print("=" * 40)

    while True:
        user_input = input("\nYou: ").strip()

        if not user_input:
            print("CodeBot: Please type something!")
            continue

        intent = get_intent(user_input)
        response = get_response(intent)
        print(f"CodeBot: {response}")

        if intent == "bye":
            break


if __name__ == "__main__":
    chat()
