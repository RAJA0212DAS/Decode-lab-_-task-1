# Project 1: Rule-Based AI Chatbot

# Knowledge Base
responses = {
    "hello": "Hi there! How can I help you?",
    "hi": "Hello! Nice to meet you.",
    "hey": "Hey! How can I help you?",
    "how are you": "I'm doing great! Thanks for asking.",
    "what is your name": "I am a Rule-Based AI Chatbot.",
    "what can you do": "I can answer predefined questions and have a simple conversation with you.",
    "who created you": "I was created as an Artificial Intelligence project.",
    "thank you": "You're welcome!",
    "thanks": "You're welcome!",
    "good morning": "Good morning! Have a wonderful day.",
    "good afternoon": "Good afternoon! How can I help you?",
    "good evening": "Good evening! How can I help you?"
}

# Exit commands
exit_commands = ["exit", "quit", "bye", "goodbye"]

print("=" * 50)
print("           RULE-BASED AI CHATBOT")
print("=" * 50)
print("Chatbot: Hello! I am your AI chatbot.")
print("Chatbot: Type 'exit', 'quit', 'bye', or 'goodbye' to end.")
print()

# Continuous conversation loop
while True:

    # Take input from user
    user_input = input("You: ")

    # Input sanitization
    user_input = user_input.lower().strip()

    # Check for empty input
    if user_input == "":
        print("Chatbot: Please enter something.")
        continue

    # Exit strategy
    if user_input in exit_commands:
        print("Chatbot: Goodbye! Have a great day!")
        break

    # Dictionary lookup with fallback response
    reply = responses.get(
        user_input,
        "I'm sorry, I don't understand that. Please try another question."
    )

    # Display chatbot response
    print("Chatbot:", reply)