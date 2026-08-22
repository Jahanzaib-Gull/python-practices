# a = "hello"
# b = 12
# c = 12.5
# d = True

# # inbuilt data structures
# List = [1,"hello",12.5,True,1,1,1,1]
# tuple = (1,"hello",12.5,True)
# set = {1,"hello",12.5,True}
# dictionary = {
#     "name": "John",
#     "age": 30,
#     "city": "New York"
# }



# # other data structures linked list, stack, queue, tree, graph, hash table, heap, trie, etc.

# print(type(a))
# print(type(b))
# print(type(c))
# print(type(d))
# print(type(List))
# print(type(tuple))
# print(type(set))
# print(type(dictionary))


# print(a)
# print(b)
# print(c)
# print(d)
# print(List)
# print(tuple)
# print(set)
# print(dictionary)


# print(List[0])
# print(tuple[0])
# print(set.pop())  # Sets are unordered, so this will remove and return an arbitrary element
# print(dictionary.values())  # This will return a view of all the values in the dictionary)


# a = "hellQ"
# # a[-1]= "o"  This will raise an error because strings are immutable in Python


# List[0] = 2  # This will work because lists are mutable in Python

# # tuple[0] = 2   This will raise an error because tuples are immutable in Python

# set.add(2)  # This will work because sets are mutable in Python

# dictionary["name"] = "Jane"  # This will work because dictionaries are mutable in Python


# List.append(3)  # This will add 3 to the end of the list
# List.remove(1)  # This will remove 1 from the list
# List.insert(1, 4)  # This will insert 4 at index 1 in the list
# List.pop()  # This will remove and return the last element of the list
# # List.sort()  This will sort the list in ascending order not in string 
# List.reverse()  # This will reverse the order of the list
# len(List)  # This will return the number of elements in the list
# List.count(1)  # This will return the number of times 1 appears in the list
# List.count(12.5)  # This will return the number of times 12.5 appears in the list
# # List.clear()  # This will remove all elements from the list

# for i in List:
#     print(i)  # This will print each element in the list

# for i in range(0,len(List)):
#     print(List[i])  # This will print the first three elements in the list  

# print(dir(list))


# Q1: print all positive and negative elements seprately from the list

# a = [1, -2, 3, -4, 5, -6, 7, -8, 9, -10]
# positive_elements = []
# negative_elements = []
# for i in a:
#     if i > 0:
#         positive_elements.append(i)
#     else:
#         negative_elements.append(i)

# print("Positive elements:", positive_elements)
# print("Negative elements:", negative_elements)

# # Q2: find mean
# def sum_of_list(lst):
#     total = 0
#     for i in lst:
#         total += i
#     return total

# def mean(lst):
#     return sum_of_list(lst) / len(lst)

# print("Mean of the list:", mean(a))

# # Q3 find greatest and smallest element and print its index
# def greatest(lst):
#     max_value = lst[0]
#     max_index = 0
#     for i in range(1, len(lst)):
#         if lst[i] > max_value:
#             max_value = lst[i]
#             max_index = i
#     return max_value, max_index

# def smallest(lst):
#     min_value = lst[0]
#     min_index = 0
#     for i in range(1, len(lst)):
#         if lst[i] < min_value:
#             min_value = lst[i]
#             min_index = i
#     return min_value, min_index

# print("Greatest element and its index:", greatest(a))
# print("Smallest element and its index:", smallest(a))


# # Q4: find 2nd gratest
# def second_greatest(lst):
#     first = second = lst[0]
#     for i in lst:
#         if i > first:
#             second = first
#             first = i
#         elif first > i > second:
#             second = i
#     return second   
# print("Second greatest element:", second_greatest(a))


# # check is it sorted or not
# def is_sorted(lst):
#     for i in range(len(lst) - 1):
#         if lst[i] > lst[i + 1]:
#             return False
#     return True
# print("Is the list sorted?:", is_sorted(a))




# tuple = (1, 2, 2, 5, 3, 4, 5, 6, 7, 8, 9, 10)

# print(tuple[0])  # This will print the first element of the tuple
# # tuple[0] = 10   This will raise an error because tuples are immutable in Python
# print(tuple.index(3))  # This will return the index of the first occurrence of 3 in the tuple
# print(tuple.count(2))  # This will return the number of times 2 appears in the tuple

# print(tuple.__add__((11, 12)))  # This will return a new tuple that is the concatenation of the original tuple and (11, 12)
# print(tuple[-1])  # This will print the last element of the tuple

# def students():
#     return("zaib",24,"male")
# info = students()

# name,age,gender = info




# set = {1, 2, 3, 4, 5, 6, 7, 8, 9, 9, 10}

# # print(set[1])  # This will raise an error because sets are unordered and do not support indexing
# print(set.pop())  # This will remove and return an arbitrary element from the set
# print(set)  # This will print the set after the pop operations

# set2 = {11, 12, 13, 14, 15}
# set2.add(16)  # This will add 16 to the set
# set2.remove(11)  # This will remove 11 from the set
# set2.discard(12)  # This will remove 12 from the set if it exists, otherwise do nothing
# set2.clear()  # This will remove all elements from the set


# print(set.union(set2))  # This will return a new set that is the union of set and set2
# print(set.intersection(set2))  # This will return a new set that is the intersection
# print(set.difference(set2))  # This will return a new set that is the difference of set and set2
# print(set.symmetric_difference(set2))  # This will return a new set that is the symmetric difference of set and set2

# print(set.issubset(set2))  # This will return True if set is a subset of set2, otherwise False
# print(set.issuperset(set2))  # This will return True if set is a superset of set2, otherwise False


# s = {1,"hello",(1,2,3),12.5,True,[1,2,3]}  # This will raise an error because lists are mutable and cannot be added to a set


# dictionary = {
#     "name": "John",
#     "age": 30,
#     "city": "New York"
# }
# print(dictionary["name"])  # This will print the value associated with the key "name"
# dictionary["age"] = 31  # This will update the value associated with the key "age"
# dictionary["country"] = "USA"  # This will add a new key-value pair to the dictionary
# print(dictionary)  # This will print the updated dictionary

# for key, value in dictionary.items():
#     print(f"{key}-> {value}")  # This will print each key-value pair in the dictionary

# dictionary.pop("city")  # This will remove the key-value pair with the key "city"
# print(dictionary)  # This will print the dictionary after the pop operation

# print(dictionary.values())  # This will return a view of all the values in the dictionary
# print(dictionary.keys())  # This will return a view of all the keys in the dictionary

# dictionary.popitem()  # This will remove and return an arbitrary key-value pair from the dictionary
# print(dictionary)  # This will print the dictionary after the popitem operation

# # dictionary.clear()  # This will remove all key-value pairs from the dictionary
# # print(dictionary)  # This will print the dictionary after the clear operation

# dictionary.update({"name": "Jane", "age": 25})  # This will update the dictionary with the new key-value pairs
# print(dictionary)  # This will print the updated dictionary

# dictionary.copy()  # This will return a shallow copy of the dictionary
# dictionary2 = dictionary.copy()  # This will create a new dictionary that is a copy of the original dictionary
# dictionary3=dictionary.fromkeys(["name", "age", "city"], "unknown")  # This will create a new dictionary with the specified keys and a default value of "unknown"
# print(dictionary3)  # This will print the new dictionary created with fromkeys

# print(dictionary.get("name"))  # This will return the value associated with the key "name"
# print(dictionary.get("height", 0))  # This will return the value associated with the key "height", or 0 if the key is not found
# dictionary.setdefault("height", 180)  # This will return the value associated with the key "height", or set it to 180 if the key is not found
# print(dictionary)  # This will print the dictionary after setting the default value for "height"
# print(dictionary.items())  # This will return a view of all the key-value pairs in the dictionary

# dictionary.popitem()  # This will remove and return an arbitrary key-value pair from the dictionary
# print(dictionary)  # This will print the dictionary after the popitem operation


# # Q1: merge 2 dictionaries
# d1 = {"a": 1, "b": 2}
# d2 = {"d": 3, "c": 4}
# # d1.update(d2)  # This will merge d2 into d1, updating d1 with the key-value pairs from d2
# # print(d1)  # This will print the merged dictionary

# for key, value in d2.items():
#     d1[key] = value  # This will add each key-value pair from d2 to d1
# print(d1)  # This will print the merged dictionary                       



# Q2 sum of all values in dictionary
# d = {"a": 1, "b": 2, "c": 3}
# # sum = 0
# # for value in d.values():
# #     sum += value  # This will add each value in the dictionary to the sum
# # print("Sum of all values in the dictionary:", sum)  # This will print the sum

# total_sum = sum(d.values())  # This will calculate the sum of all values in the dictionary using the built-in sum function
# print("Sum of all values in the dictionary:", total_sum)  # This will print the


# Q3 Count the frequency of each element in a list using a dictionary
# l = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
# frequency = {}
# for element in l:
#     if element in frequency:
#         frequency[element] += 1  # This will increment the count for the element if it already exists in the dictionary
#     else:
#         frequency[element] = 1  # This will initialize the count for the element to 1 if it does not exist in the dictionary
# print("Frequency of each element in the list:", frequency)  # This will print the frequency dictionary


# Q4  Combine two dicts, adding values for common keys.
# d1 = {'a': 100, 'b': 200, 'c':300}
# d2 = {'a': 300, 'b': 200, 'd':400}
# for key in d2:
#     if key in d1.keys():
#         d1[key] += d2[key]  # This will add the value from d2 to the existing value in d1 for common keys
#     else:
#         d1[key] = d2[key]  # This will add the key-value pair from d2 to d1 if the key does not exist in d1

# print("Combined dictionary with added values for common keys:", d1)  # This will print the combined dictionary