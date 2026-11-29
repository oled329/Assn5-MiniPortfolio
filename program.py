#!/usr/bin/env Python3

import random

def randomDyeRoll(roll):
    if roll.lower() != "n" and roll.lower() != "y":
        return "Error: Invalid input. Please try again."
    if roll.lower() == "y":
        rolledDye = random.randint(1, 6)
        return rolledDye
    
def main():
    print("Dye Roller\n")
    roll = input("Will you roll the dye? (y/n): ")
    counter = 0
    while True:
        if roll.lower() == "n":
            break
        number = randomDyeRoll(roll) 
        print(f"{number}")
        print()
        if roll.lower() == "y":
            counter += 1
        roll = input("Will you roll the dye? (y/n): ")
    if counter == 1:
        print("You rolled the dye 1 time.")
    print()
    if counter > 1:
        print(f"You rolled the dye {counter} times.")
    print("Goodbye!")
    
if __name__ == "__main__":
    main()