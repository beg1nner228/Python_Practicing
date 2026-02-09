import os

with open("my_text.txt", "a") as my_file:
    my_file.write("Python!!!!")
    print(open("my_text.txt", "r").read())


# if os.path.exists("my_text.txt"):
#     os.remove("my_text.txt")
#
# print("No such file")

# os.remove("myfile.txt") to remove any file you want