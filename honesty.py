val = input("Write the value of a variable: ")
print("The value you wrote is", val)
ans = input("Is that correct? (y/n): ")

while True:
    if ans == "y":
        print("Thanks for being honest!")
        break
    elif ans == "n":
        print("Fuck you, lying scumbag.")
        break
    print("Input unrecognized.")
    ans = input("Try again (y/n): ")
