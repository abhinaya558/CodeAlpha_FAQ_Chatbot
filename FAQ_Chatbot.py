print("=" * 70)
print("          CODEALPHA INTELLIGENT FAQ CHATBOT")
print("=" * 70)

name = input("Enter Your Name: ")

print(f"\nWelcome, {name}!")
print("I am an AI FAQ Chatbot.")
print("I can answer questions about AI, Python, Machine Learning, and Data Science.")
print("\nType 'help' to view available questions.")
print("Type 'exit' to quit the chatbot.\n")

faq = {
    "what is ai":
    "Artificial Intelligence (AI) enables machines to perform tasks that normally require human intelligence.",

    "what is machine learning":
    "Machine Learning is a subset of AI that allows computers to learn from data without explicit programming.",

    "what is deep learning":
    "Deep Learning is an advanced branch of Machine Learning that uses neural networks with multiple layers.",

    "what is python":
    "Python is a powerful programming language widely used in AI, Machine Learning, Web Development, and Data Science.",

    "what is data science":
    "Data Science involves collecting, analyzing, and interpreting data to generate valuable insights.",

    "what is chatbot":
    "A chatbot is a software application that interacts with users through text or voice conversations.",

    "who developed python":
    "Python was developed by Guido van Rossum and first released in 1991.",

    "what is generative ai":
    "Generative AI creates new content such as text, images, music, and videos using AI models."
}

questions_answered = 0

while True:

    user_question = input("\nYou: ").lower().strip()

    if user_question == "exit":
        print("\n===================================")
        print("        SESSION SUMMARY")
        print("===================================")
        print("User Name:", name)
        print("Questions Answered:", questions_answered)
        print("Thank you for using CodeAlpha Intelligent FAQ Chatbot!")
        break

    elif user_question == "help":
        print("\nAvailable Questions:")
        for question in faq:
            print("•", question)

    elif user_question in faq:
        print("\nBot:", faq[user_question])
        questions_answered += 1

    else:
        print("\nBot: Sorry, I don't have information about that question.")
        print("Type 'help' to view available questions.")
