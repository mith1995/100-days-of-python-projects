# Using the absolute file path from the root directory of the project
# with open("/Users/mip95/OneDrive/Desktop/my_first_file.txt", "r") as f:
#     print(f.read())

# with open("D:/mithlesh/my_first_file.txt", "r") as f:
#     print(f.read())

# Using the relative file path
# Path Can be like this: Day 24/ 100 Days of .../ PycharmProjects/
with open("../../../OneDrive/Desktop/my_first_file.txt", "r") as f:
    print(f.read())