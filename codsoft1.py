print("🤖 ChatBot: Hello! Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    if user == "hello" or user == "hi":
        print("🤖 ChatBot: Hello! How are you?")
    
    elif "how are you" in user:
        print("🤖 ChatBot: I'm doing great! Thanks for asking.")
    
    elif "your name" in user:
        print("🤖 ChatBot: My name is Python ChatBot.")
    
    elif "help" in user:
        print("🤖 ChatBot: I can answer simple questions like greetings, time, and my name.")
    
    elif "time" in user:
        from datetime import datetime
        current_time = datetime.now().strftime("%H:%M:%S")
        print(f"🤖 ChatBot: Current time is {current_time}")
    
    elif user == "bye":
        print("🤖 ChatBot: Goodbye! Have a nice day. 👋")
        break
    
    else:
        print("🤖 ChatBot: Sorry, I don't understand that.")
