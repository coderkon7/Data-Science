import re, random
from colorama import Fore, init
from datetime import datetime
import pytz



init(autoreset=True)

# Local Data
destinations = {
    "beaches": ["Bali", "Malidives", "Phuket"],
    "mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],
    "cities": ["Tokyo", "Paris", "New York"]
}

cities = {
    "Montreal": "America/Montreal",
    "New York": "America/New York"
}

jokes = ["Why don't programmers like nature? Too many bugs!",
         "Why did the computer go to the doctor? Because it had a virus!",
         "Why do travelers always feel warm? Because of all their hot spots!"
         ]

example_news = {"coffee shop":"A new coffee shop just opened last week, with many people commenting on the quality of drink to cost ratio being very good.",
                "hiking spot":"With the reopening of a hiking trail previously closed due to flooding, many people have been reported being more physicaly active because of the beauty of that trail.",
                "new overpass": "A new overpass has begun construction leaving many truck drivers excited because they previously had to stop at multiple traffic lights on the perimeter highway."
                }


# Instead of using specific pre-programmed keywords, using NLP would be able greatly improve how the computer processes what the user is saying.
# Sometimes keywords aren't enough to determine what the user is saying. Such as if the user types something that includes the keyword but doesn't have the same meaning because of the surrounding words.
# Or if it includes multiple keywords for different functions.
# Ex: I don't want to go travel right now, so can you give me the news?
keywords = {"recommend": ["travel", "beaches", "mountains", "cities", "resort", "hotel"],
            "weather update": ["weather", "temperature", "wind", "sunny", "rainy", "cloudy"],
            "news update": ["news", "story", "newspaper"],
            "local time": ["time", "clock"],
            "packing tips": ["packing", "pack", "bags", "suitcase"],
            "tell joke": ["joke", "laugh", "funny"],
            "show help": ["help", "assistance"],
            "exit": ["exit", "leave", "bye", "goodbye", "farewell", "stop"]
            }




def normalize_input(text):
    return re.sub(r"\s+", " ", text.strip().lower())

def recommend():
    print(Fore.CYAN + "TravelBot: Beaches, mountains, or cities?")
    preference = input(Fore.YELLOW + f"{name}: ")
    preference = normalize_input(preference)

    if preference in destinations:
        suggestion = random.choice(destinations[preference])
        print(Fore.GREEN + f"TravelBot: How about {suggestion}?")
        print(Fore.CYAN + "TravelBot: Do you like it? (yes/no)")
        answer = input(Fore.YELLOW + f"{name}: ").lower()

        if answer == "yes":
            print(Fore.GREEN + f"TravelBot: Awesome! Enjoy {suggestion}!")
        elif answer == "no":
            print(Fore.RED + "TravelBot: Let's try another.")
            recommend()
        else:
            print(Fore.RED + "TravelBot: I'll suggest again.")
            recommend()

    else:
        print(Fore.RED + "TravelBot: Sorry, I don't have that type of destination.")

    show_help()

def weather_update():
    city = normalize_input(input(Fore.CYAN + "TravelBot: Do you want to know the weather in Chicago, Paris, or Sydney?"))
    if city == "chicago":
        print(Fore.CYAN + "TravelBot: The weather in Chicago is currently 14 degrees Celsius, with winds at 12 km/h.")
    elif city == "paris":
        print(Fore.CYAN + "TravelBot: The weather in Paris is currently 23 degrees Celsius, with winds at 33 km/h.")
    elif city == "sydney":
        print(Fore.CYAN + "TravelBot: The weather in Sydney is currently 26 degrees Celsius, with winds at 4 km/h")
    else:
        print(Fore.RED + "TravelBot: Oops, I don't have that city! Please choose Chicago, Paris, or Sydney. Please try again.")
        weather_update()

def news_update():
    print(Fore.CYAN + "TravelBot: Here is a local news story!")
    print(Fore.YELLOW + "TravelBot: ", random.choice(list(example_news.values())))
    option = normalize_input(input(Fore.CYAN + "TravelBot: Would you like another story? (yes/no)"))
    if option == "yes":
        news_update()
    elif option == "no":
        print(Fore.CYAN + "TravelBot: No problem!")
    else:
        pass
def local_time():
    city = normalize_input(input(Fore.CYAN + "TravelBot: Would you like to know the time in Chicago, Paris, or Sydney?"))


    # PLEASE NOTE: The time be off by 1 hour likely due to a recent change in Manitoba's time. I couldn't figure out how to fix it

    print(Fore.RED + "PLEASE NOTE: The time may be off by 1 hour likely due to a recent change in Manitoba's time.")
    
    
    if city == "chicago":
        print("The time in New York right now in 24-hour format is: " + datetime.now(pytz.timezone("America/New_York")).strftime("%H:%M:%S"))
    elif city == "paris":
        print("The time in Paris right now in 24-hour format is: " + datetime.now(pytz.timezone("Europe/Paris")).strftime("%H:%M:%S"))
    elif city == "sydney":
        print("The time in Sydney right now in 24-hour format is: " + datetime.now(pytz.timezone("Australia/Sydney")).strftime("%H:%M:%S"))



def packing_tips():
    print(Fore.CYAN + "TravelBot: Where to?")
    location = normalize_input(input(Fore.YELLOW + f"{name}: "))
    print(Fore.CYAN + "TravelBot: How many days?")
    days = input(Fore.YELLOW + f"{name}: ")

    print(Fore.GREEN + f"TravelBot: Packing tips for {days} days in {location}")
    print(Fore.GREEN + "- Pack versatile clothes.\n- Bring chargers/adapters.\n- Check the weather forecast.")

def tell_joke():
    print(Fore.YELLOW + f"TravelBot: {random.choice(jokes)}")

def show_help():
    print(Fore.MAGENTA + "\nI can:")
    print(Fore.GREEN + ""
    "- Recommend travel spots\n"
    "- Provide a weather update\n"
    "- Show the latest news\n"
    "- Display the local time for different cities\n"
    "- List packing tips\n"
    "- Tell a joke\n")
    print(Fore.CYAN + "If you need help type 'help' to bring up this page, or if you want to exit type 'exit'.")


def chat():
    print(Fore.CYAN + "Hello! I'm TravelBot.")
    global name
    name = input(Fore.YELLOW + "Your name? ").strip().lower().capitalize() 
    print(Fore.GREEN + f"Nice to meet you, {name}!")

    show_help()

    while True:
        user_input = input(Fore.YELLOW + f"{name}: ")
        user_input = normalize_input(user_input)

        if any(word in user_input for word in keywords["recommend"]):
            recommend()
        elif any(word in user_input for word in keywords["weather update"]):
            weather_update()
        elif any(word in user_input for word in keywords["news update"]):
            news_update()
        elif any(word in user_input for word in keywords["local time"]):
            local_time()
        elif any(word in user_input for word in keywords["packing tips"]):
            packing_tips()
        elif any(word in user_input for word in keywords["tell joke"]):
            tell_joke()
        elif any(word in user_input for word in keywords["show help"]):
            show_help()
        elif any(word in user_input for word in keywords["exit"]):
            print(Fore.CYAN + "TravelBot: Safe travels! Goodbye!")
            break

        else:
            print(Fore.RED + "TravelBot: Could you rephrase?")

if __name__ == "__main__":
    chat()