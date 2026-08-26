

# a = 10
# b = 12

# print(a+b)

#functional approach

# def addition(a,b):
#     print(a+b)


# addition(10,12)

#oops

# class car:
#     color = "black" # attributr 

#     def hello(): #method
#         print("Hello")

# #you can acces attributes and methods 
# print(car.color)

# car.hello()        



#objects

# class bags:
#     name = "baggify"

#     def details(self):
#         print("Hello this is a bag company")

# reebok = bags()
# campus = bags()
            
# print(bags.name)
# print(reebok.name)


# # reebok.details()

# # PS E:\Python\python-practices> python -u "e:\Python\python-practices\oops_in_python\main.py"
# # baggify
# # baggify
# # Traceback (most recent call last):
# #   File "e:\Python\python-practices\oops_in_python\main.py", line 46, in <module>
# #     reebok.details()
# #     ~~~~~~~~~~~~~~^^
# # TypeError: bags.details() takes 0 positional arguments but 1 was given
# # PS E:\Python\python-practices> (Set-E

# reebok.details()



# class Bags:

#     def __init__(self, material, zips, pockets):
#         self.material = material
#         self.zips = zips
#         self.pockets = pockets 

# reebok = Bags("leather",3,2)
# campus = Bags("polyster", 2,4)


# print(reebok.material)


# class Animal:
#     a = 12  #class attribute

#     def __init__(self, name):
#         self.name = name #instance attribute

#     def hello(self): #instance method this will object
#         print(f"How are you my name is {self.name}")

#     @classmethod # class method  this will class 
#     def details(cls):
#         print(f"How are you my name is {cls.a}")

#     @staticmethod #this is static method it will not target any location
#     def speak():
#         print("i am a static method")


# obj = Animal("lion")

# obj.name = "elephant"

# obj.hello()

# obj.details()



# Inheritance 


# class Animal: #parent 
#     a = 12
#     def __init__(self, name):
#         self.name = name

#     def details(self):
#         print(f"hello {self.name}")

# class Humans(Animal): #child
#     pass

# obj = Animal("lion")

# obj2 = Humans("Bilal")

# obj2.details()
# print(obj2.a)

# #child object has power to access attributes and methods of parent


# class BagFactory:
#     def __init__(self,material,zips,pockets):
#         self.material = material
#         self.zips = zips
#         self.pockets = pockets

#     def details(self):
#         print("Your bag details are :")
#         print(self.material)
#         print(self.zips)
#         print(self.pockets)


# class Reebok(BagFactory):
#     def __init__(self, material, zips, pockets,color):
#         super().__init__(material, zips, pockets)
#         self.color=color

#     def details(self):
#         print(self.color)
#         return super().details()

# #multi level inheritence
# class Campus(Reebok):
#     def __init__(self, material, zips, pockets, color,size):
#         super().__init__(material, zips, pockets, color)
#         self.size = size


# bag1 = BagFactory("leather",3,4)

# bag2 = Reebok("polyster",4,2,"black")


#multiple inheritence
# class Animal:
#     def __init__(self,name):
#         self.name = name


# class Humans:
#     def __init__(self,id):
#         self.id = id


# class Robots(Humans,Animal):
#     def __init__(self, id,name):
#         Humans.__init__(id)
#         Animal.__init__(name)

# robo = Robots(12,"zebo")




# polymorphism (many forms but same name)

# def hello():
#     print("hello")

# def hello():
#     print("Hi")



# class Animal:
#     def speak(self):
#         print("Animals do not speak ")

# class humans:
#     def speak(self):
#         print("humans can speak")



# obj = Animal()
# obj2 = humans()


# obj.speak()
# obj2.speak()


#method overriding(we need inheritance)

# class Animal():
#     b = 11
#     def __init__(self,name):

#         self.name = name

#     def details(self):
#         print(f"{self.name}")


# class Humans(Animal):
#     a = 12
#     def __init__(self, name):
#         super().__init__(name)

#     def details(self):
#         super().details()
#         print(f"my name is {self.name}")


# obj = Humans("zaib")

# obj.details()


# # mehod overloading(do not exist in python)

# class hello:
#     def speak(self,a):
#         print(f"how are you")
#     def speak(self,a,b):
#         print("hello")


#Encapsulation

# not protected
# class Animal:
#     a=12 #public class attribute

# print(Animal.a)



# class Factory:
#     __name = "BMW"  #private attribute
#     _old = 12 # python does not support protected modifier the underscore is only for other language developers 
#     def __init__(self,type,tyre,color):
#         self.color = color #public instance attribute
#         self.__tyre =tyre
#         self.type = type

#     def __details(self): #private method
#         print(f"i am {self.name} and {self._age} old")

    
# class hello(Factory):
#     # print(Factory.__name)#also cannot access
#     pass


# car1 = Factory("sedan","MRF","black")

# # print(car1.__name)# cannot acces outside 
# # car1.__details()


#how private can be accesssed
# class hello:
#     __a=12

#     @classmethod
#     def info(cls):
#         print(cls.__a)


# obj = hello()

# obj.info()






#Abstraction

# from abc import ABC,abstractmethod

# class enforce(ABC):
#     @abstractmethod
#     def start():
#         pass

# class bike(enforce):
#     def start():
#         pass

# class car(enforce):
#     def start():
#         pass

# class truck(enforce):
#     def start():
#         pass


# obj1 = bike()
# obj2 = car()
# obj3 = truck()




#Dunder methods (starts and end with __  they automatically performed when things connected to them triggers)


# class Animal:
#     def __init__(self,name):
#         self.name = name

#     def __str__(self):
#         return f"my name is {self.name}"

# obj = Animal("lion")

# print(obj) there are many dunder methods



# class numbers:
#     def __init__(self,num):
#         self.num = num

#     def __add__(self, other):
#         return self.num + other.num

#     def __eq__(self, value):
#         return self.num == value.num

# n1 = numbers(21)
# n2 = numbers(11)

# print(n1+n2)    


# print(n1 == n2)




# a=12
# b=11

# print(a+b)
# print(type(a))

# print(dir(int))

# v=[12,45,55] end of oops