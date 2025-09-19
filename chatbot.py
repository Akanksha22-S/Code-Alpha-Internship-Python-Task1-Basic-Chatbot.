def chatbot():
    while True:
        greeting = input("you:").lower()
        if greeting == "hello":
            print("chatbot:hi")
        elif greeting == "how are you":
            print("chatbot:Fine,thanks!")
        elif greeting == "bye":
            print("chatbot:Good bye")
            break
        else:
            print("Sorry! I am not sure to respond to that.")
chatbot()
    
