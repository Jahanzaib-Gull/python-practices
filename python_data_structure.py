a = "hello"
b = 12
c = 12.5
d = True

# inbuilt data structures
List = [1,"hello",12.5,True]
tuple = (1,"hello",12.5,True)
set = {1,"hello",12.5,True}
dictionary = {
    "name": "John",
    "age": 30,
    "city": "New York"
}



# other data structures linked list, stack, queue, tree, graph, hash table, heap, trie, etc.

print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(List))
print(type(tuple))
print(type(set))
print(type(dictionary))


print(a)
print(b)
print(c)
print(d)
print(List)
print(tuple)
print(set)
print(dictionary)


print(List[0])
print(tuple[0])
print(set.pop())  # Sets are unordered, so this will remove and return an arbitrary element
print(dictionary.values())  # This will return a view of all the values in the dictionary)


a = "hellQ"
# a[-1]= "o"  This will raise an error because strings are immutable in Python


List[0] = 2  # This will work because lists are mutable in Python

tuple[0] = 2  # This will raise an error because tuples are immutable in Python

set.add(2)  # This will work because sets are mutable in Python

dictionary["name"] = "Jane"  # This will work because dictionaries are mutable in Python