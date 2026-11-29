sentence = input("Enter a sentence: ")

letters = {}

for char in sentence:
    if char != " ":
        if char in letters:
            letters[char] += 1
        else:
            letters[char] = 1

for key, value in letters.items():
    print(f"{key}: {value}")