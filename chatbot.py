# chatbot.py
import random
import re
import time


class SimpleChatbot:
    def __init__(self):
        self.name = "ChatBot"
        self.responses = {
            'greeting': [
                "Hello! How can I help you today?",
                "Hi there! What can I do for you?",
                "Hey! Nice to meet you.",
                "Greetings! How are you doing today?"
            ],
            'goodbye': [
                "Goodbye! Have a great day!",
                "See you later!",
                "Bye! It was nice talking to you.",
                "Farewell! Come back anytime."
            ],
            'thanks': [
                "You're welcome!",
                "Happy to help!",
                "Anytime!",
                "My pleasure!"
            ],
            'how_are_you': [
                "I'm just a chatbot, but I'm functioning well! How about you?",
                "I don't have feelings, but I'm working properly. How are you?",
                "I'm doing great! Thanks for asking. How are you?"
            ],
            'what_can_you_do': [
                "I can chat with you about simple topics. Try asking me about the weather, time, or just have a conversation!",
                "I'm a simple chatbot. I can respond to greetings, tell you the time, and have basic conversations.",
                "I can answer simple questions, tell you the current time, and respond to greetings and goodbyes."
            ],
            'default': [
                "I'm not sure I understand. Could you rephrase that?",
                "Interesting. Could you tell me more?",
                "I see. What else would you like to talk about?",
                "I'm still learning. Could you try saying that differently?"
            ]
        }

    def get_time(self):
        """Return the current time"""
        return time.strftime("%H:%M")

    def get_date(self):
        """Return the current date"""
        return time.strftime("%Y-%m-%d")

    def respond(self, user_input):
        """Generate a response based on user input"""
        user_input = user_input.lower()

        # Check for greetings
        if re.search(r'\b(hi|hello|hey|greetings|howdy)\b', user_input):
            return random.choice(self.responses['greeting'])

        # Check for goodbye
        elif re.search(r'\b(bye|goodbye|see you|farewell|exit|quit)\b', user_input):
            return random.choice(self.responses['goodbye'])

        # Check for thanks
        elif re.search(r'\b(thanks|thank you|appreciate it)\b', user_input):
            return random.choice(self.responses['thanks'])

        # Check how are you
        elif re.search(r'how are you|how do you do', user_input):
            return random.choice(self.responses['how_are_you'])

        # Check what the bot can do
        elif re.search(r'what can you do|your capabilities|what do you do', user_input):
            return random.choice(self.responses['what_can_you_do'])

        # Check for time
        elif re.search(r'\btime\b', user_input):
            return f"The current time is {self.get_time()}"

        # Check for date
        elif re.search(r'\b(date|today)\b', user_input):
            return f"Today's date is {self.get_date()}"

        # Check for name
        elif re.search(r'your name|who are you', user_input):
            return f"My name is {self.name}. I'm a simple chatbot."

        # Default response
        else:
            return random.choice(self.responses['default'])


def main():
    chatbot = SimpleChatbot()
    print(f"{chatbot.name}: Hello! I'm a simple chatbot. Type 'quit' to exit.")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ['quit', 'exit', 'bye', 'goodbye']:
            print(f"{chatbot.name}: {random.choice(chatbot.responses['goodbye'])}")
            break

        response = chatbot.respond(user_input)
        print(f"{chatbot.name}: {response}")


if __name__ == "__main__":
    main()# chatbot.py
import random
import re
import time

class SimpleChatbot:
    def __init__(self):
        self.name = "ChatBot"
        self.responses = {
            'greeting': [
                "Hello! How can I help you today?",
                "Hi there! What can I do for you?",
                "Hey! Nice to meet you.",
                "Greetings! How are you doing today?"
            ],
            'goodbye': [
                "Goodbye! Have a great day!",
                "See you later!",
                "Bye! It was nice talking to you.",
                "Farewell! Come back anytime."
            ],
            'thanks': [
                "You're welcome!",
                "Happy to help!",
                "Anytime!",
                "My pleasure!"
            ],
            'how_are_you': [
                "I'm just a chatbot, but I'm functioning well! How about you?",
                "I don't have feelings, but I'm working properly. How are you?",
                "I'm doing great! Thanks for asking. How are you?"
            ],
            'what_can_you_do': [
                "I can chat with you about simple topics. Try asking me about the weather, time, or just have a conversation!",
                "I'm a simple chatbot. I can respond to greetings, tell you the time, and have basic conversations.",
                "I can answer simple questions, tell you the current time, and respond to greetings and goodbyes."
            ],
            'default': [
                "I'm not sure I understand. Could you rephrase that?",
                "Interesting. Could you tell me more?",
                "I see. What else would you like to talk about?",
                "I'm still learning. Could you try saying that differently?"
            ]
        }

    def get_time(self):
        """Return the current time"""
        return time.strftime("%H:%M")

    def get_date(self):
        """Return the current date"""
        return time.strftime("%Y-%m-%d")

    def respond(self, user_input):
        """Generate a response based on user input"""
        user_input = user_input.lower()

        # Check for greetings
        if re.search(r'\b(hi|hello|hey|greetings|howdy)\b', user_input):
            return random.choice(self.responses['greeting'])

        # Check for goodbye
        elif re.search(r'\b(bye|goodbye|see you|farewell|exit|quit)\b', user_input):
            return random.choice(self.responses['goodbye'])

        # Check for thanks
        elif re.search(r'\b(thanks|thank you|appreciate it)\b', user_input):
            return random.choice(self.responses['thanks'])

        # Check how are you
        elif re.search(r'how are you|how do you do', user_input):
            return random.choice(self.responses['how_are_you'])

        # Check what the bot can do
        elif re.search(r'what can you do|your capabilities|what do you do', user_input):
            return random.choice(self.responses['what_can_you_do'])

        # Check for time
        elif re.search(r'\btime\b', user_input):
            return f"The current time is {self.get_time()}"

        # Check for date
        elif re.search(r'\b(date|today)\b', user_input):
            return f"Today's date is {self.get_date()}"

        # Check for name
        elif re.search(r'your name|who are you', user_input):
            return f"My name is {self.name}. I'm a simple chatbot."

        # Default response
        else:
            return random.choice(self.responses['default'])

def main():
    chatbot = SimpleChatbot()
    print(f"{chatbot.name}: Hello! I'm a simple chatbot. Type 'quit' to exit.")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ['quit', 'exit', 'bye', 'goodbye']:
            print(f"{chatbot.name}: {random.choice(chatbot.responses['goodbye'])}")
            break

        response = chatbot.respond(user_input)
        print(f"{chatbot.name}: {response}")

if __name__ == "__main__":
    main()