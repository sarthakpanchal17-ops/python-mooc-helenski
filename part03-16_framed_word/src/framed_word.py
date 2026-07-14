# Write your solution here
string = input("Word:")
print("*" * 30)
inside = 28
spaces = inside - len(string)
left = spaces // 2
right = spaces - left
print("*" + (" " * left) + string + (" " * right) + "*")
print("*" * 30)