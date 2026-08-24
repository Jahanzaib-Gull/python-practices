def createfile():
    pass

def readfile():
    pass

def updatefile():
    pass

def deletefile():
    pass








print("press 1 to write data to the file")
print("press 2 to read data from the file")
print("press 3 to update data in the file")
print("press 4 to delete data from the file")


a = int(input("Enter your choice: "))

if a == 1:
    createfile()
elif a == 2:
    readfile()
elif a == 3:
    updatefile()
elif a == 4:
    deletefile()    