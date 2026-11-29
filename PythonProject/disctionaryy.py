dice_sums = {}

for i in range(1, 7):
    for j in range(1, 7):
        s = i + j
        if s not in dice_sums:
            dice_sums[s] = []
        dice_sums[s].append((i, j))

for s in range(2, 13):
    print(s,dice_sums[s])


def pangram(s):
    s = s.lower()
    cnt=0
    letters = []
    for ch in s:
        if ch >= 'a' and ch <= 'z':
            if ch not in letters:
                letters.append(ch)
            else:
                cnt=1

    x=len(letters)+cnt
    if x < 26:
        return 3
    if x == 26:
        return 1
    return 2
print(pangram("The five boxing wizards jump quickly "))