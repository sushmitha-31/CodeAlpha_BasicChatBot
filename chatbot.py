def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you today?"
    elif "how are you" in user_input:
        return "I'm just a bot, but I'm doing great! How about you?"
    elif "your name" in user_input:
        return "I am CodeAlpha ChatBot, your virtual assistant."
    elif "bye" in user_input or "exit" in user_input:
        return "Goodbye! Have a great day!"
    elif "help" in user_input:
        return "Sure! You can ask me about my name, greet me, or say goodbye."
    else:
        return "I'm sorry, I don't understand that yet."

def main():
    print("CodeAlpha Basic ChatBot")
    print("Type 'bye' or 'exit' to quit.\n")

    while True:
        user_input = input("You: ")
        response = chatbot_response(user_input)
        print(f"Bot: {response}")
        
        if "bye" in user_input.lower() or "exit" in user_input.lower():
            break

if __name__ == "__main__":
    main()