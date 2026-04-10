import time
from random import randint, sample

# Functions

def generate_secret_number(length: int) -> str:
    """Generates a random number of defined length. Number cannot start with zero and all digits are unique."""

    first_number = randint(1, 9)    # generates number on the 1st position of secret number - chooses from all digits 1-9 (first cannot be zero)
    digits_list = [x for x in range(10) if x != first_number]   # set for other numbers - excluding the 1st chosen number, from 0-9
    other_numbers = sample(digits_list, length - 1)   # generates X numbers from digits_list (X is length of secret number)
    secret_number = str(first_number) + "".join(map(str, other_numbers)) # conversion of the secret_number to string
    return secret_number                                # returns the generated number


def validate_user_input(length: int, attempt: str) -> list[str]:
    """This function validates user's input. The rules are: digits only, not starting with zero, unique digits, length of number is equal to defined length."""

    error_msg: list[str] = []

    # check 1: all characters must be numeric
    if not attempt.isnumeric():
        non_numeric = "".join(char for char in attempt if not char.isdigit())
        error_msg.append(f"Input must be numeric only, your input contains these non-numeric characters: {non_numeric}.")
    # check 2: length of user attempt must be the same as of secret number
    if len(attempt) != length:
        error_msg.append(f"Input must have {length} characters, your input has {len(attempt)} character(s).")
    # check 3: digits in user attempt must be unique
    if len(set(attempt)) != len(attempt):
        duplicity = ", ".join(set(char for char in attempt if attempt.count(char) > 1))
        error_msg.append(f"Input digits must be unique, your input contains these duplicate characters: {duplicity}.")
    # user attempt cannot start with 0
    if attempt.startswith("0"):
        error_msg.append("Input cannot start with zero.")
    
    return error_msg


def count_bulls_cows(number: str, attempt: str) -> tuple[int, int]:
    """This function counts the number of bulls and cows for user's attempt. Bull = correct digit + position, cow = correct digit + incorrect position."""
    bulls = 0
    cows = 0

    for i in range(len(number)):
        # check if user guessed bull(s)
        if attempt[i] == number[i]:
            bulls += 1
        # check if user guessed cow(s)
        elif attempt[i] in number:
            cows += 1

    return bulls, cows


# Game

if __name__ == "__main__":
    while True:
        # secret number generation
        SECRET_NUMBER_LENGTH = 4
        secret_number = generate_secret_number(SECRET_NUMBER_LENGTH)

        # say hello to the user
        print(f"Hi there!\n{"-"*47}\nI've generated a random {SECRET_NUMBER_LENGTH} digit number for you.")
        print(f"Let's play a bulls and cows game.\n{"-"*47}")

        # game begins
        attempts = 0                    # counter of user attempts
        start_time = time.time()        # save the start time

        while True:
            user_attempt = input(f"Enter a number:")

            if not user_attempt:
                continue

            if user_attempt == "q":
                print("Game terminated by user. See you next time! :)")
                break

            # input validation
            error_msg = validate_user_input(SECRET_NUMBER_LENGTH, user_attempt)

            if error_msg:
                print(f"Error: Your input has {len(error_msg)} issue(s): \n")
                print("\n".join(error_msg))
                print("\nPlease try again. \n" + "-" * 20)
                continue
            
            attempts += 1

            # count of bulls and cows
            bulls, cows = count_bulls_cows(secret_number, user_attempt)
            
            # result
            if bulls == SECRET_NUMBER_LENGTH:
                attempts_plural = "s" if attempts != 1 else ""
                end_time = time.time()
                total_time = end_time - start_time
                minutes = int(total_time // 60)
                seconds = int(total_time % 60)

                # Statistics
                with open("stats.txt", "a", encoding="utf-8") as file:
                    current_time = time.strftime("%d.%m.%Y %H:%M:%S")
                    file.write(f"{current_time} | Attempts: {attempts} | Time: {minutes}m {seconds}s\n")

                print(f"Congratulations! You guessed the secret number ({secret_number}) in {attempts} attempt{attempts_plural}, it took you {minutes} minute(s) and {seconds} second(s).")
                break
            else:
                bulls_plural = "s" if bulls != 1 else ""
                cows_plural = "s" if cows != 1 else ""
                print(f"{bulls} bull{bulls_plural}, {cows} cow{cows_plural}. Try again.")
                # another user's attempt

        play_again = input("\nDo you want to play again? (y/n): ").lower()      # does user want to play again?

        if not play_again.startswith("y"):
            print("Thanks for playing! See you next time.")
            break   # end game