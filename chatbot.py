from datetime import datetime
import random

responses = {
    "hello": "Hello!  Welcome to DecodeBot.",
    "hi": "Hi! How can I help you?",
    "hey": "Hey! Nice to meet you!",
    "how are you": "I'm doing great. Thanks for asking!",
    "what is your name": "I'm DecodeBot, your rule-based AI chatbot.",
    "who created you": "I was created by Gopi Chand during the DecodeLabs AI Internship.",
    "python": "Python is a simple and powerful programming language.",
    "ai": "Artificial Intelligence enables machines to perform intelligent tasks.",
    "machine learning": "Machine Learning helps computers learn from data.",
    "thank you": "You're welcome! 😊",
    "thanks": "Happy to help! 😊",
    "good morning": "Good Morning! ☀️ Have a wonderful day.",
    "good afternoon": "Good Afternoon! 🌞",
    "good evening": "Good Evening! 🌇",
    "good night": "Good Night! 😴 Sleep well."
}

motivations = [
    "Believe in yourself!",
    "Every expert was once a beginner.",
    "Keep learning and never give up.",
    "Small progress every day leads to big success.",
    "Success comes from consistent practice."
]

jokes = [
    "Why do programmers prefer Python? Because it doesn't bite! 😂",
    "Why was the computer cold? It forgot to close its Windows! 😂",
    "Why do Python programmers wear glasses? Because they can't C! 😄"
]

known_questions = 0
unknown_questions = 0

print("=" * 50)
print("🤖 Welcome to DecodeBot")
print("DecodeLabs AI Internship - Project 1")
print("=" * 50)
print("Type 'help' to see available commands.")
print("Type 'bye' or 'exit' to quit.\n")

while True:

    user_input = input("You: ").lower().strip()

    if user_input in ["bye", "exit", "quit", "goodbye"]:
        print("\nBot: Thank you for chatting with me.")
        print("Have a wonderful day! 👋")
        break

    elif user_input == "help":
        print("\nAvailable Commands")
        print("- hello")
        print("- hi")
        print("- how are you")
        print("- python")
        print("- ai")
        print("- machine learning")
        print("- time")
        print("- date")
        print("- joke")
        print("- motivate me")
        print("- thank you")
        print("- bye / exit\n")

    elif user_input == "time":
        print("Bot:", datetime.now().strftime("%I:%M:%S %p"))
        known_questions += 1

    elif user_input == "date":
        print("Bot:", datetime.now().strftime("%d %B %Y"))
        known_questions += 1

    elif user_input == "joke":
        print("Bot:", random.choice(jokes))
        known_questions += 1

    elif user_input == "motivate me":
        print("Bot:", random.choice(motivations))
        known_questions += 1

    else:
        reply = responses.get(user_input)

        if reply:
            print("Bot:", reply)
            known_questions += 1
        else:
            print("Bot: Sorry, I don't understand that.")
            print("Type 'help' to see available commands.")
            unknown_questions += 1

print("\n" + "=" * 50)
print("Conversation Summary")
print("=" * 50)
print("Known Questions   :", known_questions)
print("Unknown Questions :", unknown_questions)
print("Total Questions   :", known_questions + unknown_questions)
print("=" * 50)
print("Thank you for using DecodeBot!")