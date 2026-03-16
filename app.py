from faq_data import faq_data

def chatbot():
    print("Welcome to FAQ Chatbot!")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ").lower()

        if user_input == "exit":
            print("Chatbot: Goodbye!")
            break

        found = False

        for keyword, answer in faq_data.items():
            if keyword in user_input:
                print("Chatbot:", answer)
                found = True
                break

        if not found:
            print("Chatbot: Sorry, I don't understand your question.")

chatbot()