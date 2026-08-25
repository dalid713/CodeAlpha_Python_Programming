def basic_chatbot():
    print("Chatbot: Hello! I am a simple rule-based chatbot. Type 'bye' to exit.")

    while True:
        user_input = input("You: ").lower().strip()

        if user_input in ["hello", "hi", "hey"]:
            print("Chatbot: Hi there!")
        elif user_input in ["how are you", "how are you doing"]:
            print("Chatbot: I'm fine, thanks for asking!")
        elif user_input in ["what is your name", "who are you"]:
            print("Chatbot: I am a basic rule-based Python chatbot.")
        elif user_input in ["bye", "goodbye", "exit"]:
            print("Chatbot: Goodbye! Have a great day!")
            break
        else:
            print("Chatbot: I'm sorry, I don't understand that. Try saying 'hello' or 'how are you'.")

if __name__ == "__main__":
    basic_chatbot()