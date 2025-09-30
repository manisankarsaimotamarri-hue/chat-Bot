from chatterbot import ChatBot

bot = ChatBot(
    "Math",
    logic_adapters=["chatterbot.logic.MathematicalEvaluation"]
)

while True:
    user_input = input("User: ")
    try:
        result = eval(user_input)
        print("Chatbot:", result)
    except Exception:
        print("Chatbot: Sorry, I can only solve math expressions.")

