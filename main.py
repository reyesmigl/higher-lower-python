# Higher Lower Game
# Miguel Reyes
# Day 14: 100 Days of Python
"""
TODO:
1. Generate two random accounts.
2. Display each account's name, description, and country.
3. Ask the user to guess which account has more followers.
4. If the guess is correct, keep the account with more followers as A
   and choose a new account B.
5. If the guess is wrong, print the user's streak and end the game.
"""

import game_data
import random
from art import logo
from art import vs


def display_account(account):
    """
    Display an account's name, description, and country.

    :param account: The account dictionary to display.
    """
    print(account['name'])
    print(account['description'])
    print(account['country'])


def generate_accounts():
    """
    Choose two different random accounts.

    :return: A tuple containing account A and account B.
    """
    account_a = random.choice(game_data.data)
    account_b = random.choice(game_data.data)
    while account_b == account_a:
        account_b = random.choice(game_data.data)
    return account_a, account_b


def user_guess():
    """
    Ask the user to choose account A or account B.

    :return: The user's uppercase guess.
    """
    guess = input("Who has more followers? Type A or B ").upper()
    return guess


def correct(account_a, account_b, guess):
    """
    Check whether the user's guess matches the account with more followers.

    :return: True if the guess is correct; otherwise, False.
    """

    if guess == "A":
        if account_a['follower_count'] > account_b['follower_count']:
            return True
        else:
            return False

    elif guess == "B":
        if account_a['follower_count'] < account_b['follower_count']:
            return True
        else:
            return False
    return False


def main():
    """Display the welcome message and run the game loop."""
    print(logo)
    print("Welcome to the Higher or Lower Game!")
    print("Your task is to guess who has more followers on Instagram")
    print("If you answer correctly, you will keep going until you are wrong.")
    print("See how high you can get your streak, good luck!")
    print()

    streak = 0
    account_a, account_b = generate_accounts()


    while True:

        display_account(account_a)
        print(vs)
        display_account(account_b)

        guess = user_guess()

        is_correct = correct(account_a, account_b, guess)

        if not is_correct:
            print(f"Your streak was: {streak}")
            break

        else:
            streak += 1
            print(f"Your streak is: {streak}")
            print(f"ROUND {streak + 1}")
            if guess == "B":
                account_a = account_b
            account_b = random.choice(game_data.data)
            while account_b == account_a:
                account_b = random.choice(game_data.data)


main()