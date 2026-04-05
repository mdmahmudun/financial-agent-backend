from chatbot.chatbot_engine import ChatbotEngine


def run_chatbot_tests():
    chatbot = ChatbotEngine()

    queries = [
        "What are the major risks for AAPL?",
        "Analyze the recent earnings of AAPL",
        "Prepare a strategy brief for AAPL"
    ]

    for q in queries:
        print("\nUSER:", q)
        response = chatbot.handle_message(q)
        print("BOT RESPONSE:\n", response)


if __name__ == "__main__":
    run_chatbot_tests()
