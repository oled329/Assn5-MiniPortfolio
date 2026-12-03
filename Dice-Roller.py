
import random

def rollDye1():
    dye1 = random.randint(1, 6)
    return dye1
def rollDye2():
    dye2 = random.randint(1, 6)
    return dye2
def total(dye1, dye2):
    rollsTotal = dye1 + dye2
    return rollsTotal

def main():
    print("Dice Roller")
    print()
    choice = input("Roll the dice? (y/n): ")
    while choice.lower() == "y":
        print()
        dye1 = rollDye1()
        print(f"Dye 1: {dye1}")
        dye2 = rollDye2()
        print(f"Dye 2: {dye2}")
        rollsTotal = total(dye1, dye2)
        print(f"Total: {rollsTotal}")
        if dye1 == 1 and dye2 == 1:
            print("Snake eyes!")
        if dye1 == 6 and dye2 == 6:
            print("Boxcars!")
        print()
        rollAgain = input("Roll again? (y/n): ")
        if rollAgain.lower() != "y":
            break
    print("Bye now!")

if __name__ == "__main__":
    main()
