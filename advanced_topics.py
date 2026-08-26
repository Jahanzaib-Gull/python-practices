


# Decorators

# class Animal:
#     @classmethod
#     def hello():
#         pass


def extra_greeting(func):
    def wrapper():
        print("hello from zaib")
        func()
        print("thank you visit again")
    return wrapper 

@extra_greeting
def greetings():
    print("good morning")


greetings()

