import random

secret_number = random.randint(1,100)
attempts = 0

while (True):
    try:
        user_guess = int(input("Enter a number (1-100): "))
        
        if user_guess < 1 or user_guess > 100:
            print("Out of range. The number must be between 1 and 100.")
            continue
            
        attempts += 1
        
        if user_guess == secret_number:
            print(f"Wonderful! You guessed the correct number: {user_guess}")
            break
            
        elif user_guess > secret_number:
            print("Too High\n")
            
        elif user_guess < secret_number:
            print("Too Low\n")
            
    except ValueError:
        print("Invalid format. Please enter an Integer")

print(f"You have guessed the correct number in {attempts} turns")
