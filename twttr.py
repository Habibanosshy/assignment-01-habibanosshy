text = input("Input: ")
vowels = ["a", "e", "i", "o", "u"]

print("Output: ", end="")
for letter in text:
    if letter.lower() not in vowels:
        print(letter, end="")

print()
