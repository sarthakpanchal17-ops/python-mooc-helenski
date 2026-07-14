# Write your solution here
string = input("Please type in a string:")
length = len(string)
for i in range(length - 1, -1, -1):
    print(string[i:])