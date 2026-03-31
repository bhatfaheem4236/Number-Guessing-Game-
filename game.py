import random
def choose_Difficulty():
    print("   Number Guessing Game ")
    print(" 1. Medium (1 -100 )")
    print(" 2. Hard (1 -500)")

    choice = input("\nEnter 1 / 2 Number: ")

    if choice == "1":
        return 1, 100
    elif choice == "2":
        return 1, 500
    else:
        print("Invalid choice! Please enter 1 or 2.")
        return 1, 100
    
def get_random_number(low, high):
    return random.randint(low , high)

def get_guess(low, high):
    while True:
        try:
            guess = int(input(f"Enter your guess ({low} - {high}): "))
            if guess<low or guess> high:
                print(f"please enter a number between {low}-{high} ")
            else:
                return guess
        except ValueError:
            print("Invalid input!. Please enter a valid Number ")
        
def check_guess(guess, secret):
    if guess<secret:
        print("Too Low! Try Higher Number ")
        return False
    elif guess>secret:
        print("Too High! Try Lower  Number")
        return False
    else:        
        print("Congratulations! You guessed the number!")
        return True
def main():
    while True:
        low , high = choose_Difficulty()    
        secret = get_random_number(low , high)
        attempts = 0

        while True:
            guess = get_guess(low, high)
            attempts += 1

            if check_guess(guess , secret):
                print(f"You got it in {attempts} attempts!")
                break

        play_again = input("\n Play Again? (y/n):")
        if play_again.lower()!= "y":
            print("Thanks For Playing ! Good Bye !")
            break

main()
