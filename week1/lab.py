count = 0
while (count < 3):
    count = count + 1
    print("Hello Geek") 



# count = 0 
# while (count == 0): print("Hello Geek") 

print("List Iteration") 
l = ["geeks", "for", "geeks"] 
for i in l: 
    print(i) 


print("\nString Iteration")
s = "Geeks" 
for i in s : 
    print(i) 


for letter in 'geeksforgeeks': 
    if letter == 'e' or letter == 's': 
        continue 
    print(letter) 



def my_function(): 
    print("Hello from a function") 

my_function() 




def my_function(fname):
     print(fname + " Refsnes") 
my_function("Emil") 
my_function("Tobias") 
my_function("Linus") 



def my_function(country = "Norway" ): 
    print("I am from " + country) 
my_function("Sweden") 
my_function("India")  
my_function() 
my_function("Brazil") 



def my_function(food): 
    for x in food:
        print(x) 

fruits = ["apple", "banana", "cherry"] 
my_function(fruits) 



def my_function(x): 
    return 5 * x 
print(my_function(3))
print(my_function(5)) 
print(my_function(9)) 



def my_function(child3, child2, child1): 
    print("The youngest child is " + child3)
    print("The middle child is " + child2)
    print("The oldest child is " + child1)


my_function(child1 = "Emil", child2 = "Tobias", child3 = "Linus") 




class Person: 
    def __init__ (self, name, age): 
        self.name = name 
        self.age = age 
    def myfunc(self):
        print("Hello my name is " + self.name) 



p1 = Person("John", 36) 
print(p1.name) 
print(p1.age) 



p1.myfunc() 