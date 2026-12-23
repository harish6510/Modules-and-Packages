import os

name = input("Enter folder name: ")

if os.path.exists(name):
    print("Folder or path already exists")
else:
    os.mkdir(name)
    print("Folder created successfully")
