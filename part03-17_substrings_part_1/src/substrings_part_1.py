# Write your solution here
string = input("Please type in a string:")
length = len(string)
for i in range(1, length + 1):
    print(string[:i])