import random
from datetime import datetime

# Simple rule-based assistant, nothing fancy.
# Matching is based on keywords found in the user's message.

reply_map = {
    "hello": ["Hi there!", "Hello!", "Hey, how can I help you?"],
    "hi": ["Hi there!", "Hello!", "Hey, how can I help you?"],
    "how are you": ["I'm fine, thanks! How about you?", "Doing good, thanks for asking!"],
    "your name": ["I'm a simple chatbot built in Python.", "Just call me Assistant :)"],
    "time": [],  # handled separately below since it needs the actual time
    "joke": [
        "Why do programmers prefer dark mode? Because light attracts bugs.",
        "Why did the function break up with the loop? It needed space.",
        "I would tell you a UDP joke, but you might not get it."
    ],
    "bye": ["Goodbye!", "See you later!", "Bye, take care!"],
    "thank": ["You're welcome!", "No problem!", "Anytime!"]
}

fallback_replies = [
    "I'm not sure I understand. Can you rephrase that?",
    "Sorry, I didn't get that. Try asking something else.",
    "Hmm, I don't have an answer for that one."
]


def get_response(message):
    normalized_text = message.lower()

    if "time" in normalized_text:
        current_time = datetime.now().strftime("%H:%M")
        return f"It's currently {current_time} on my end."

    for keyword, reply_options in reply_map.items():
        if keyword in normalized_text and reply_options:
            return random.choice(reply_options)

    return random.choice(fallback_replies)


def chat():
    print("Assistant: Hi! Type 'bye' to end the chat.")

    while True:
        message = input("You: ").strip()

        if not message:
            continue

        normalized_message = message.lower()
        if "bye" in normalized_message:
            print("Assistant:", random.choice(reply_map["bye"]))
            break

        bot_reply = get_response(message)
        print("Assistant:", bot_reply)


if __name__ == "__main__":
    chat()