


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


# def info(**kwargs):
#     return kwargs

# print(info(name="zaib",age=21,profession = "AI engineer"))




# def extra_greeting(func):
#     def wrapper(a,b,c):
#         print("hello from zaib")
#         func(a,b,c)
#         print("thank you visit again")
#     return wrapper 


# @extra_greeting
# def addition(a,b,c):
#     print(a+b+c)

# addition(1,2,3)


# def extra_greeting(func):
#     def wrapper(*args,**kwargs):
#         print("hello from zaib")
#         func(*args,**kwargs)
#         print("thank you visit again")
#     return wrapper 


# @extra_greeting
# def addition(a,b,c):
#     print(a+b+c)

# addition(1,2,3)




#Comprehensions — One-liners
# a=1111111111

# print("even" ) if a %2 ==0 else print("odd") #ternary operation



# list Comprehensions
# a=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]

# b=[i for i in a if i%2==0]

# # for i in a:
# #     if i%2==0:
# #         b.append(i)

# print(b)


# # List comprehension
# squares = [x**2 for x in range(5)]         # [0,1,4,9,16]
# evens   = [x for x in range(10) if x%2==0]  # [0,2,4,6,8]

# # Dict comprehension
# squared = {x: x**2 for x in range(5)}   # {0:0,1:1,2:4...}

# # Set comprehension
# unique = {x%3 for x in range(10)}  



#lambda function

# def check(a):
#     if a %2==0:
#         print("even")
#     else:
#         print("odd")

# check(12)


# check = lambda x: print("even") if x%2==0 else print("odd")

# check(12)


# def addition(a,b):
#     print(a+b)

# addition(10,20)



# addition = lambda a,b : a+b

# print(addition(10,20))





#map(), filter(), zip()

# nums = [1, 2, 3, 4, 5]

# # map — transform every item
# doubled = list(map(lambda x: x*2, nums))  # [2,4,6,8,10]

# # filter — keep items that pass the test
# evens = list(filter(lambda x: x%2==0, nums)) # [2,4]

# # zip — combine two lists into pairs
# names  = ["A", "B", "C"]
# scores = [90, 85, 78]
# pairs  = list(zip(names, scores))



# a=["zaib","haris","ali","bilal"]

# len_of_a = list(map(len,a))

# print(len_of_a)



# cel = [0,20,30,35]



# farenheights = list(map(lambda x: (x*(9/5)+35),cel))

# print(farenheights)