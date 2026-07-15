# file = open("sample.txt", "w")
# string = """Hi
# Hello
# How are You"""
# file.write(string)
# file.close()
# print("sample.txt file created and content also adds")


## reading content from file
# with open("sample.txt", 'r') as file:
#     data = file.read()
#     print(data[:5])
#     print("Data:", data)
# print("Data readed successfully")


##readline() and readlines()
# with open("sample.txt", 'r') as file:
#     line = file.readline()
#     lines = file.readlines()
#     print("Line:", line)
#     print("Lines:", lines)
# print("Program completed")


## add 1 - n numbers into file
# n = int(input())
# with open("sample.txt", "w") as file:
#     for i in range(n):
#        file.write(str(i))
# print("completed")


## add 1 - n numbers into file
n = int(input())
with open('output.txt', 'w') as file:
    for i in range(1, n+1):
        file.write(str(i) + " ")

