a = "Sharon , Shalom & Benjameen"
b = "Barak & Shimon"
c = ""

for i in a:
	for j in b:
		if (i == j):
			c = c + i
			break

print(c)
arr = [16, 3, 16, 18, 2, 17, 3, 15, 7, 7, 2, 8, 14, 2, 9]
num = arr[0]
N = len(arr)
M_F = 1

for i in range(N-1):
	c = 1
	for k in range(i+1, N):
		if (arr[i] == arr[k]):
			c += 1
	if c > M_F:
		M_F = c
		num = arr[i]

if M_F > 1:
	print(M_F, 'times, the number', num)
else:
	print('All elements are unique')

a = "Sharon , Shalom & Benjameen"
b = "Barak & Shimon"
c = ""
d = ""

for i in a:
	if (i not in c):
		for j in b:
			if (i == j):
				c = c + i
				break
	else:
		d += i

c += d
print(c)


