# syntax errors
# print("Hello, World!"

# if 5 > 3:
# print("5 is greater than 3")


# these are some of the common exceptions in python
# ZeroDivisionError

# type error

# # value error   
# num = int("hello")




a= int(input("Enter a number: "))
b= int(input("Enter another number: "))

# print(a/b)
try:
    print(a/b)
except Exception as err:
    print(f"Error: {err}")
else:
    print("Division successful!")
finally:
    print("Execution completed.") # it will always execute whether there is an exception or not
    
    

name = input("Enter your name: ")