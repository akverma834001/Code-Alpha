# Task 4: Basic Chatbot
# Save this file as: basic_chatbot.py

def get_chatbot_response(user_input):
    """Processes user input and returns a predefined response using if-elif logic."""
    text = user_input.strip().lower()

    if text in ["hello", "hi", "hey"]:
        return "Hi there! How can I help you today?"
    elif text in ["how are you", "how are you?", "how are you doing"]:
        return "I'm fine, thanks! How about you?"
    elif text in ["what is your name", "what's your name", "who are you"]:
        return "I'm a simple rule-based chatbot."
    elif text in ["help", "what can you do"]:
        return "You can greet me, ask how I'm doing, or say 'bye' to exit."
    elif text in ["bye", "goodbye", "exit", "quit"]:
        return "Goodbye! Have a great day!"
    else:
        return "I'm not sure I understand. Type 'help' to see what I can answer."

def run_chatbot():
    """Main loop to handle chatbot interactions."""
    print("=" * 40)
    print("            BASIC CHATBOT             ")
    print("=" * 40)
    print("Chatbot: Hello! Type 'bye' or 'exit' to end our chat.\n")

    while True:
        user_message = input("You: ")
        
        # Skip empty inputs
        if not user_message.strip():
            continue

        response = get_chatbot_response(user_message)
        print(f"Chatbot: {response}\n")

        # Break the loop if the exit condition is met
        if user_message.strip().lower() in ["bye", "goodbye", "exit", "quit"]:
            break

if __name__ == "__main__":
    run_chatbot()