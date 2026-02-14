age = int(input("Please enter your age: "))
try:
    if age > 18:
        print("You are allowed")

    else:
        print("You are not allowed")

except ValueError:
    print("Invalid input")