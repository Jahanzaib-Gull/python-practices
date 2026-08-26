


# Decorators

# class Animal:
#     @classmethod
#     def hello():
#         pass


# def extra_greeting(func):
#     def wrapper():
#         print("hello from zaib")
#         func()
#         print("thank you visit again")
#     return wrapper 

# @extra_greeting
# def greetings():
#     print("good morning")


# greetings()



#  *args and **kwargs

# def addition(*args):
#     s=0
#     for i in args:
#         s= s+i
#     return s

# print(addition(3,3,3))


def info(**kwargs):
    return kwargs

print(info(name="zaib",age=21,profession = "AI engineer"))