#!/usr/bin/env Python3

import random

def randomDyeRoll(roll):
    if roll.lower() == "y":
        rolledDye = random.randint(1, 6)
        return rolledDye
    elif roll.lower() != str:
        return "Error: Invalid answer. Please try again."
    else:
        return "Goodbye!"

def main():
    print("Dye Roller\n")
    roll = input("Will you roll the dye (y/n): ")
    counter = 0
    while True:
        number = randomDyeRoll(roll)
        print(f"{number}!")
        print()
        counter += 1
        retry = input("Roll again? (y/n): ")
        if retry != "y":
            break
    print(f"You rolled the dye {counter} times.")
    print("Goodbye!")
    
if __name__ == "__main__":
    main()