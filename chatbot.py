# ==================================
# PROJECT 1: RULE-BASED AI CHATBOT
# ==================================

# 1. Dictionary-based Knowledge Base

knowledge_base = {
    "hello": "Hello! How can I help you?",
    "hi": "Hi! Nice to meet you!",
    "how are you": "I am doing great! How are you?",
    "what is your name": "I am your AI chatbot!",
    "thanks": "You're welcome!",
    "good morning": "Good morning! Have a wonderful day!",
    "what is python": "Python is a popular programming language!",
    "bye": "Goodbye! Have a nice day!"
}


# 2. Welcome Message

print("==============================")
print("   WELCOME TO AI CHATBOT")
print("==============================")
print("Type 'bye' to exit the chatbot.")


# 3. Continuous Conversation Loop

while True:

    # Get and sanitize user input
    user_input = input("\nYou: ").lower().strip()

    # 4. Exit Condition
    if user_input == "bye":
        print("Bot:", knowledge_base.get("bye"))
        break

    # 5. Find Response in Knowledge Base
    response = knowledge_base.get(
        user_input,
        "Sorry, I don't understand that."
    )

    # 6. Display Response
    print("Bot:", response)


# End of Chatbot Program