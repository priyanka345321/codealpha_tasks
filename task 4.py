# 🔹 Smarter Rule-Based Chatbot

def chatbot():
    print("🤖 Chatbot is ready! (type 'bye' to exit)")
    while True:
        user = input("You: ").lower()   # take input in lowercase

        # 🔹 Rule-based replies
        if user in ["hello", "hi", "hey"]:
            print("Bot: Hi there! 👋")
        elif user in ["how are you", "how r u"]:
            print("Bot: I'm fine, thanks! How about you? 😊")
        elif "your name" in user:
            print("Bot: I'm ChatBot 1.0 🤖, nice to meet you!")
        elif "weather" in user:
            print("Bot: I'm not a weather app 🌦️, but I hope it's sunny!")
        elif "joke" in user:
            print("Bot: 😂 Why don’t skeletons fight each other? Because they don’t have the guts!")
        elif user in ["thanks", "thank you"]:
            print("Bot: You're welcome! 🙌")
        elif user in ["bye", "exit", "quit"]:
            print("Bot: Goodbye! 👋 Have a great day!")
            break
        else:
            print("Bot: Sorry, I don't understand that ❓")

# 🔹 Run chatbot
chatbot()
