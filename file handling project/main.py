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
    try:
        name = input("Enter the name of the file: ")
        path = Path(name)
        if path.exists():
            with open(path,"r") as f:
                content = f.read
                print(f"Your file content is \n {content}")
        else:
            print("file doses not exist")
    except Exception as err:
        print(f"an error occured as {err}")



def updatefile():
    try:
        name = input("Enter the name of the file: ")
        path = Path(name)
        if path.exists():
            print("Operations")
            print("1. Rename file")
            print("1. Apprend file")
            print("1. Overwrite file")

            choice = int(input("Enter your choice: "))

            if choice == 1:
                newname = ("Enter new name")
                newpath = Path(newname)
                if not newpath.exists():
                    path.rename(newpath)
                    print("Renamed successfully")
                else:
                    print("file name already exists")
            elif choice == 2:
                with open(path,"a") as f:
                    data = input("What yo u want to append :-")
                    f.write(" "+data)
                print("successfully appended")
            elif choice == 3:
                with open(path,"w") as f:
                    data = input("What yo u want to overwrite :-")
                    f.write(data)
                print("successfully overwrite")
    except Exception as err:
        print(f"an error occured as {err}")



def deletefile():
    try:
        name = input("Enter the name of the file: ")
        path = Path(name)
        if path.exists():
            path.unlink()
            print("file deleted")
        else:
            print("no file exists")
    except Exception as err:
        print(f"an error occured as {err}")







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