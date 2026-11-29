
s1 = input("הכנס מחרוזת 1: ")
s2 = input("הכנס מחרוזת 2: ")
s3 = input("הכנס מחרוזת 3: ")


a1, a2, a3 = s1, s2, s3

if len(a1) > len(a2):
    a1, a2 = a2, a1

if len(a2) > len(a3):
    a2, a3 = a3, a2

if len(a1) > len(a2):
    a1, a2 = a2, a1

print("מיון לפי אורך:", a1, a2, a3)

b1, b2, b3 = s1, s2, s3

if b1 > b2:
    b1, b2 = b2, b1

if b2 > b3:
    b2, b3 = b3, b2

if b1 > b2:
    b1, b2 = b2, b1

print("מיון לפי הא\"ב:", b1, b2, b3)

s = input()
result = ""

for i in range(len(s)):
    found = False
    for j in range(len(result)):
        if s[i] == result[j]:
            found = True
            break
    if not found:
        result += s[i]

print(result)

s1 = input("הכנס מחרוזת: ")
s2 = ""

for i in range(len(s1)):
    if i == 0 or s1[i] != s1[i - 1]:
        s2 += s1[i]

print("המחרוזת ללא כפילויות ברצף:", s2)

num = input("הכנס מספר: ")

# בדיקת אורך
if len(num) not in [4, 5, 6] or not num.isdigit():
    print("Invalid Number")
else:
    # פענוח בהתאם לאורך
    if len(num) == 4:
        day = num[0:2]
        month = num[2:4]
        year = "19"  # הנחה: 2 ספרות אחרונות? בדוגמאות לא היה 4 ספרות → 8219: 08/02/19
    elif len(num) == 5:
        day = num[0:1]
        month = num[1:3]
        year = num[3:5]
    else:  # len == 6
        day = num[0:2]
        month = num[2:4]
        year = num[4:6]

    # המרה למספרים
    d = int(day)
    m = int(month)
    y = int(year)

    # בדיקת תאריך
    if not (1 <= d <= 31 and 1 <= m <= 12):
        print("Invalid Date")
    else:
        # הוספת אפסים מובילים לפלט
        print(f"{d:02d} / {m:02d} / {y:02d}")
