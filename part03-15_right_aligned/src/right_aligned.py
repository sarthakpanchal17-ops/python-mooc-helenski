# Write your solution here
string = input("Please type in a string: ")
star = 20 - len(string)
if len(string) == 20:
    print(string)
else:
    print("*" * star + string)