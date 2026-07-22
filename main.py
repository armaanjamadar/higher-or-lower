import os
from art import logo, vs
from game_data import data
import random
import subprocess

def clear_screen():
    """Clears the screen."""
    subprocess.run("cls" if os.name == "nt" else "clear", shell=True)

def end_game():
    """Ends the game."""
    clear_screen()
    print(logo)
    print(f"Sorry, that's wrong. Final score: {score}\n")

def formatted_print(option):
    """Takes the option data and returns it in a printable format."""
    option_name = option['name']
    option_description = option['description']
    option_country = option['country']
    return f"{option_name}, a {option_description}, from {option_country}"

def is_correct_answer(guess, a_followers, b_followers):
    """Returns true or false depending on whether the answer is correct."""
    if a_followers > b_followers:
        return guess == 'A'
    else:
        return guess == 'B'

score = 0
option_a = random.choice(data)
while True:
    clear_screen()
    print(logo)
    if score > 0:
        print(f"You're right! Current score: {score}.")
    print(f"Compare A: {formatted_print(option_a)}")
    print(vs)
    option_b = random.choice(data)
    while option_b == option_a:
        option_b = random.choice(data)
    print(f"Compare B: {formatted_print(option_b)}")
    user_guess = input("Who has more followers? Type 'A' or 'B': ").upper()
    if user_guess != 'A' and user_guess != 'B':
        print("\nPlease enter a valid input.\n")
        break
    elif is_correct_answer(user_guess, option_a['follower_count'], option_b['follower_count']):
        score += 1
        option_a = option_b
    else:
        end_game()
        break