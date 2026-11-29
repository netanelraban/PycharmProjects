import random



cnt=0
max_cnt=0
for i in range(30):
    x = random.randint(10, 50)
    while x % 10 != 0:
        x = random.randint(10, 50)
    if x == 10:
        cnt += 1
    else:
        if cnt>max_cnt:
            max_cnt = cnt
            cnt=0

print(max_cnt)

cnt = 0

for i in range(30):
    x = random.randint(100, 999)
    while x % 2 == 0:
        x = random.randint(100, 999)
    if x % 5 == 0:
        cnt += 1

print(cnt)