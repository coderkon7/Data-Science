import colorama
import random

destinations = {"tropical": ["Costa Rica", "Dominican Republic", "Bahamas"],
                "winter": ["Artic", "Antartica"]}

jokes = ["What bars can't keep someone in jail? A chocolate bar and granola bar.", "Why "]




def chat():
    while True:
        user_input = input("What would you like help with? Type destinations for travel ideas, jokes if you want me to tell you a joke, and exit or bye to leave the conversation. ").strip().lower()

        if user_input == "destinations":
            input("What kind of place do you want to visit? Type tropical, winter, or city. ").strip().lower()
            if input() == "tropical":
                input(f"Do you like {random.choice(destinations['tropical'])}? (yes/no) ").strip().lower()
                if input() == "yes":
                    print("Great! Would you like me to list ")
            elif input() == "winter":
                input(f"Do you like {random.choice(destinations['tropical'])}? (yes/no) ").strip().lower()
            elif input() == "city":
                input(f"Do you like {random.choice(destinations['tropical'])}? (yes/no) ").strip().lower()
            else:
                print("I didn't understand that. Please try again.")