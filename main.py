from pathlib import Path
import os


def createfile():
    try:
        name = input("Enter your file name -  ")
        path = Path(name)
        if not path.exists():
            with open(path, 'w') as fs:
                data = input("Enter the text - \n")
                fs.write(data)
            print("file created successfully")

        else:
            print("Sorry, file already exist with the same name.")

    except Exception as err:
        print("Sorry an error occured", err)
        

def readfile():
        
        try:
            name = input("Please enter file name ")
            path = Path(name)
            if path.exists():
                with open(path, "r") as fs:
                    data = fs.read()
                print(data)
        
            else:
                print("File does not exist.")

        except Exception as err:
            print("Sorry an error occured as ", err )
        

def updatefile():

    try:
        name = input("Please enter the file name  ")
        path = Path(name)

        if path.exists():
            print("Enter 1 if you want to rename the file. ")
            print("Enter 2 if you want to add text to the file ")
            print("Enter 3 if you want to edit and overwrite the text ")
        
            x = int(input("Enter your choice "))

            if x == 1:
                new_filename = input("Please enter new file name")
                new_path = Path(new_filename)

                if not new_path.exists():
                    path.rename(new_path)
                    print("File name updated successfully.")
                
                else:
                    print("Name already exists. Enter a different name")


            elif x == 2:
                with open(path, 'a') as fs:
                    data = input("Enter your text to add -    ") 
                    fs.write(data)
                
                print("Text added successfully")

            elif x == 3:
                with open(path, 'w') as fs:
                    data = input("Enter the text you want to overwrite. ")         
                    fs.write(data)
                print("File overwritten")
    except Exception as err:
        print("An error occured  ",  err)


def deletefile(): 

    try:
        filename = input("Please enter the file name  ")
        path = Path(filename)
        if path.exists():
            os.remove(path)
            print("File deleted succesfully.")

        else:
            print("File does not exist")

    except Exception as err:
        print("An error occured  ",  err)





print("Enter 1. if you want to create a file")
print("Enter 2. if you want to read a file")
print("Enter 3. if you want to update a file")
print("Enter 4. if you want to delete a file")

a = int(input("Enter the choice  "))

if a == 1:
    createfile()

if a == 2:
    readfile()

if a == 3:
    updatefile()

if a == 4:
    deletefile()
