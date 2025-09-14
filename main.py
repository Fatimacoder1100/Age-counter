try:
    age = int(input("Enter your age: "))
    print("Your age is ", age)
    if age % 2 == 0:
        print("Your age is an even number.")
    else:
        print("Your age is an even number.")

except ValueError:
    print("Invalid input.Please enter a numeriacal number.")