from pathlib import Path
import os



def createfile():
    try:
        name = input("Enter the name of the file: ")
        path = Path(name)
        if not path.exists():
            with open(path,"w") as f:
                data = input("what you want to write:-")
                f.write(data)
            print("file created successfully")
        else:
            print("error file name already exists")
    except Exception as err:
        print(f"an error occured as {err}")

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