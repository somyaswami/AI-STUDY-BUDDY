#AI STUDY BUDDY (rule based chat assistant)

import datetime
import time


print("Hello! I'm your AI Study Buddy. How can I assist you with your studies today?")
print("You can ask me to explain concepts, provide examples, or help with practice questions.")
# chatbot memeory creation [dicitionary of responses]
responses = {
    "hello": "Hello! How can I help you today?",
    "how are you": "I'm just a program, but I'm here to help you with your studies!",
    "who are you": "i am smart ai chatbot",
    "motivate me ": "Believe in yourself! You can achieve anything you set your mind to.",
    "happy": "Happiness is the key to success. Keep smiling!",
     "sad": "It's okay to feel sad sometimes. Remember, after the rain comes the",
     "explain functions": "Functions are reusable blocks of code that perform a specific task. They help in organizing code and improving readability.",
}

def GetresponsesofBot(userinput):
    for key in responses:
        if key in userinput:
            return responses[key]
    return "I'm sorry, I don't have an answer for that. Can you ask something else?"

#take user input and respond
while True:
   userinput =input("please ask your question: ").lower()
   reply = GetresponsesofBot(userinput)
   print(reply)
   if userinput == "exit" or userinput == "quit":
         print("Goodbye! Happy studying!")
         break