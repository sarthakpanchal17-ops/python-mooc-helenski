# Write your solution here
word = input("Please type in a word:")
character = input("Please type in a character:")
if character in word:
    index = word.find(character)
    if index <= len(word) - 3:
        print(word[index:index + 3])
    