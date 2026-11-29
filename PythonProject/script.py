for i in range (5):
    print("")
    for j in range (5):
        print("*",end="")
print("next")
for i in range(5):
    print("")
    for j in range(5 - i):
        print("*", end="")
print("next")
for i in range(6):
    print("")
    for j in range(i):
        print("*", end="")
print("next")
for i in range(5):
    for j in range(5):
        if i == 0 or i == 4 or j == 0 or j == 4:
            print("*", end="")
        else:
            print(" ", end="")
    print()

print("next")
rows = 3
for i in range(rows):
    # print leading spaces
    for s in range(rows - i - 1):
        print(" ", end="")
    # print stars
    for j in range(2 * i + 1):
        print("*", end="")
    print()  # move to next line





