# file = open("file.txt", "w")

# data = input("Enter data to write to the file: ")
# file.write(data)
# file.close()


# file = open("file.txt", "r")

# print(file.read())
# file.close()


file = open("file.txt", "a")

dta = input("Enter data to append to the file: ")
file.write(dta)
file.close()