
# Number Guessing Game
import random
attempts=0
# Generate a random secret number between 1 and 100
secret_number = random.randint(1, 100)

# Ask the user if they want to play
user = input("Do you want to play Number Guessing Game? Press Y for Yes and N for No (Y/N): ").lower()

# If user agrees to play
if user == "y":
    print("========== Welcome to Number Guessing Game ==========")
    print("===== Thank you for playing with us =====")

    # Loop until the user guesses the correct number
    while True:
        guess = int(input("Choose a number between 1 and 100: "))
        attempts +=1

        if guess < secret_number:
            print("Your guess is too low!")

        elif guess > secret_number:
            print("Your guess is too high!")


        else:
            print("=========================================")
            print("🎉 You won!")
            print(f"You guessed it right in ====> {attempts} attempts :)")
            print("=========================================")
            break


# If user does not want to play
elif user == "n" :
    print("Thank you! See you next time!")

# If user enters invalid input
else:
    print("You wrote something wrong!")
