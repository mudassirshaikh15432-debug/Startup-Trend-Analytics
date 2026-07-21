from preprocess import load_and_clean_data
from chatbot import chatbot

df = load_and_clean_data()

print("===== Startup Trend Analytics Chatbot =====")

while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        print("Bot: Goodbye! 👋")
        break

    print("Bot:", chatbot(question, df))