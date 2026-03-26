print("🤖 AI Chatbot Started (type 'exit' to stop)\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "exit":
        print("Bot: Goodbye! 👋")
        break

    elif "hello" in user_input:
        print("Bot: Hello! How can I help you?")

    elif "how are you" in user_input:
        print("Bot: I'm just code, but I'm doing great 😄")

    elif "your name" in user_input:
        print("Bot: I'm your Python chatbot 🤖")

    elif "python" in user_input:
        print("Bot: Python is awesome for building projects!")

    elif "bye" in user_input:
        print("Bot: See you soon 👋")
        break

    else:
        print("Bot: Sorry, I didn't understand that.")