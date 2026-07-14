# Write your solution here
number = int(input("Please type in a number: "))
start = 1
end = number
while start <= end:
    print(start)
    start += 1
    if start <= end:
        print(end)
        end -= 1