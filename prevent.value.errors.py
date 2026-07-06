#write a small program to get the user's age from the terminal without value error  zero division error

try:
    age = int(input("enter your age : "))
    print(f' age: {age}')
    income = 20000
    risk = income/age
except ZeroDivisionError:
    print("age cannot be zero")
except ValueError:
    print("Invalid valued is entered!")