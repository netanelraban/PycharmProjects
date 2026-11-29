

string=str(input())
for i in string:
    print(i)
    print(i)
digits=0
lower=0
upper=0
other=0
for i in string:
    if i.isdigit():
        digits += 1
    elif i.islower():
        lower += 1
    elif i.isupper():
        upper += 1
    else:
        other += 1

print(f"ספרות: {digits}    אותיות קטנות: {lower}    אותיות גדולות: {upper}    תווים אחרים: {other}")
string2=""
for i in string:
    if i.islower():
        string2 += i
    elif i.isupper():
        string2 += i

print(string2)
string3=str(input())
maxcnt=0
for i in string3:
    cnt=0
    if i.islower():
        cnt += 1
    elif i.islower() and cnt>maxcnt:
        maxcnt=cnt
        cnt=0

print(maxcnt)