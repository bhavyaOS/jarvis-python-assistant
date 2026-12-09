# ==========================================
# JARVIS v1.0 🤖 🐍- Personal Assistant
# GitHub Project 1
# Made By Bhavya Datta
# ==========================================

# ------------------------------------------
# Section 1 — Introduction and imports
# import, print(), functions and input()
# ------------------------------------------

# Import the time module to display the current time.
import time

# Import the webbrowser module to open websites.
import webbrowser

# Display the welcome messages when JARVIS starts.
print("Hello! I am Jarvis")
print("I am your personal assistant")

# Define a function that introduces JARVIS to the user.
# The name parameter receives the user's name.
def introduce(name):
    # Display a personalised greeting.
    print("Hello " + name + ". I am JARVIS v1.0 created by @Bhavya Datta")
    # Welcome the user.
    print("Nice to meet you, " + name)
    # Ask how the user is feeling.
    print("How are you? ")

# Ask the user to enter their name.
# input() collects the text entered by the user.
name = input("What is your name sir? ")

# Call the introduce() function and pass the user's name to it.
introduce(name)


# ------------------------------------------
# Section 2 — File handling and memory
# try, except, open(), read(), write() and close()
# ------------------------------------------

# Try to open the memory.txt file and read the saved favourite game.
try:
    # Open memory.txt in read mode ("r") to access its existing content.
    file = open("memory.txt", "r")

    # Read all the text from the file and store it in the content variable.
    content = file.read()

    # Remove the label so favourite_game contains only the game name.
    favourite_game = content.replace("My favourite game is ", "")

    # Close the file after finishing reading from it.
    file.close()

# Run this block if memory.txt does not exist.
except FileNotFoundError:
    # Tell the user that the memory file could not be found.
    print("Memory file not found, sir.")

    # Ask the user to enter their favourite game for the first time.
    favourite_game = input("What is your favourite game? ")

    # Open memory.txt in write mode ("w").
    # This creates the file if it does not exist.
    file = open("memory.txt", "w")

    # Save the favourite game inside the file.
    file.write(f"My favourite game is {favourite_game}")

    # Close the file after saving the information.
    file.close()


# ------------------------------------------
# Section 3 — Lists and loops
# Lists, indexing, while, for and membership checks
# ------------------------------------------

# A list stores several favourite games in one variable.
# Each game is an item, and the first item is at index 0.
favourite_games = ["GTA V", "Uncharted 4","Batman Arkham City", "Spiderman 2"]

# index keeps track of which list item the while loop is on.
index = 0

# while loop version
# Keep going while index is still less than the number of games.
# len() returns how many items are in the list.
while index < len(favourite_games):
    # favourite_games[index] reads the game at the current position.
    print(favourite_games[index])
    # Move to the next item. Without this, the loop would never end.
    index +=1

print("")

# for loop version
# range(len(...)) produces the indexes 0, 1, 2 and 3.
# i is the current index on each pass through the loop.
print("Your favourite games are: ")
for i in range(len(favourite_games)):
    # i + 1 prints a human-friendly number starting at 1, not 0.
    print(f"{i+1}. {favourite_games[i]}")

# The in operator checks whether a value is a member of the list.
if "Spiderman 2" in favourite_games:
    print("Yes sir, Spiderman 2 is in your favourite games list.")
else:
    print("No sir, Spiderman 2 is not in your favourite games list.")


# ------------------------------------------
# Section 4 — Game responses and commands
# Functions, conditionals, strings and lists
# ------------------------------------------

# Define a function that prints a response based on the game name.
# The game parameter receives whichever game is passed in.
def game_response(game):
    # .lower() ignores capital letters, so "Spiderman 2" and "spiderman 2" both match.
    if game.lower() == "spiderman 2":
        print("\nYes, " + game + " has amazing superhero open-world gameplay")
    elif game.lower() == "minecraft":
        print("\nKeep making awesome creations with " + game + " like cities, farms, houses or even Ender Dragon in the End dimension.")
    # or lets several different spellings count as the same game.
    elif game.lower() == "gta v" or game.lower() == "gta" or game.lower() == "grand theft auto" or game.lower() == "grand theft auto v":
        print("\nit has and always will be the best open-world heist game with iconic characters")
    # else runs when none of the conditions above were true.
    else:
        print("Wonderful, it must be a really good game then! Enjoy!")

# This list stores the command words JARVIS understands.
# The help command prints this list later.
commands = ["hello", "game", "update game", "time", "calculate", "help", "youtube", "google", "open website", "bye"]

# Call game_response and pass the saved favourite game as the argument.
game_response(favourite_game)


# ------------------------------------------
# Section 5 — Calculator
# Nested loops, input validation, exceptions and return
# ------------------------------------------

# Define a function that performs basic calculations.
def calculator():

    # The outer loop repeats the whole calculation until the user says no.
    while True:

        # Get first number
        # This inner loop keeps asking until the user types a real number.
        while True:
            try:
                # float() turns the typed text into a decimal number.
                number1 = float(input("What is the first number? "))
                # break leaves this inner loop once the number is valid.
                break
            # ValueError happens when the text cannot be converted to a number.
            except ValueError:
                print("That is not a valid number.")

        # Get second number
        while True:
            try:
                number2 = float(input("What is the second number? "))
                break
            except ValueError:
                print("That is not a valid number.")

        # Ask for operation
        # strip() removes extra spaces. lower() ignores capital letters.
        operation = input("What operation? (add, subtract, multiply or divide) ")

        if operation.strip().lower() == "add":
            print(number1 + number2)
        elif operation.strip().lower() == "subtract":
            print(number1 - number2)
        elif operation.strip().lower() == "multiply":
            print(number1 * number2)
        elif operation.strip().lower() == "divide":
            try:
                print(number1 / number2)
            # ZeroDivisionError happens if the second number is 0.
            except ZeroDivisionError:
                print("You cannot divide by zero, sir.")
        else:
            print("I don't understand that operation yet, sir.")

        # Ask whether to calculate again
        # This inner loop repeats until the answer is exactly yes or no.
        while True:
            prompt = input("Would you like to perform another calculation? (yes/no) ").strip().lower()

            if prompt == "yes":
                # break leaves only this inner loop, so the outer loop starts again.
                break
            elif prompt == "no":
                # return leaves the whole calculator() function and goes back to JARVIS.
                return
            else:
                print("Please enter yes or no, sir.")


# ------------------------------------------
# Section 6 — Main command system
# global, dictionaries, webbrowser.open() and the main program loop
# ------------------------------------------

# command is the text the user typed, passed in from the main loop.
def command_response(command):

    # global lets this function change the favourite_game variable
    # that was created earlier, instead of making a new local one.
    global favourite_game

    # .lower() means "Hello" and "hello" are treated as the same command.
    if command.lower() == "hello":
        print("Hi "+ name + ", hope you are doing well")
    elif command.lower() == "game":
        print("Your favourite game is " + favourite_game)
    elif command.lower() == "bye":
        print("Bye, talk to you soon!")
        # Return "bye" so the main loop knows it should stop.
        return "bye"
    elif command.lower() == "time":
        # strftime formats the current time. %I is the hour, %M the minutes, %p is AM/PM.
        current = time.strftime("%I:%M %p")
        print(f"The current time is {current}")
    elif command.lower() == "youtube":
        # webbrowser.open() asks the computer to open this address.
        webbrowser.open("https://www.youtube.com")
        print("Opening YouTube, sir.")
    elif command.lower() == "google":
        webbrowser.open("https://www.google.com")
        print("Opening Google for you, sir.")
    elif command.lower() == "help":
        # Loop through the commands list and print each command name.
        for command in commands:
            print(command)
    elif command.lower() == "open website":

        ask_website = input("Which website, sir?(type options to check) ").strip()

        # A dictionary pairs a key (the website name) with a value (its URL).
        websites = {
            "google": "https://www.google.com",
            "youtube": "https://www.youtube.com",
            "wikipedia": "https://www.wikipedia.org",
            "python org": "https://www.python.org",
            "github": "https://github.com"
        }

        # Stay in this loop until the typed name is one of the dictionary keys.
        while ask_website.lower() not in websites:
            if ask_website.lower() == "options":
                print("Available Websites: ")
                # Looping over a dictionary gives its keys, which are the website names.
                for website in websites:
                    print(website)
            else:
                print("Sorry, sir. I don't recognise that website.")

            ask_website = input("Which website, sir?(type options to check) ").strip()

        # Look up the URL that belongs to the chosen website name, then open it.
        webbrowser.open(websites[ask_website.lower()])
        print("Opening website, sir.")

    elif command.lower() == "calculate":
        # Call the calculator function defined above.
        calculator()

    elif command.lower() == "update game":

        # Keep asking until the user types a game name that is not empty.
        while True:
            new_game = input("What is your new favourite game? ").strip()

            if new_game:
                break
            else:
                print("Please enter your favourite game, sir.")

        # Update the variable JARVIS uses for the rest of this session.
        favourite_game = new_game

        # Open memory.txt in write mode so the new game replaces the old one.
        file = open("memory.txt", "w")

        file.write(f"My favourite game is {favourite_game}")

        file.close()

        print("Your favourite game has been updated successfully.")

    else:
        print("Sorry, sir. I don't recognise that command.")
        print("Type 'help' to see the available commands.")


# The main program loop. JARVIS keeps asking for a command until the user says bye.
while True:
    prompt = input("\nWhat would you like me to do? \n Here are the options: \n(hello, game, update game, time, calculate, help, youtube, google, open website, bye) ")
    # strip() removes spaces at the edges. lower() makes the command easier to match.
    prompt = prompt.strip().lower()

    # Pass the command into command_response and store anything it returns.
    result = command_response(prompt)

    # "bye" is the signal returned above. break leaves this loop and ends the program.
    if result == "bye":
        break
