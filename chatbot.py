Python 3.13.1 (tags/v3.13.1:0671451, Dec  3 2024, 19:06:28) [MSC v.1942 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> print("🤖 AI Chatbot")
... print("Type 'bye' to exit.\n")
... 
... while True:
...     user_input = input("You: ").lower()
... 
...     if user_input == "hello" or user_input == "hi":
...         print("Bot: Hello! How can I help you?")
... 
...     elif user_input == "how are you":
...         print("Bot: I'm doing great! Thanks for asking.")
... 
...     elif user_input == "what is your name":
...         print("Bot: I am a Rule-Based AI Chatbot.")
... 
...     elif user_input == "bye" or user_input == "exit" or user_input == "quit":
...         print("Bot: Goodbye! Have a great day.")
...         break
... 
...     else:
