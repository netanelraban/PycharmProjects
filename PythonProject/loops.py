
x=int(input("Enter a number: "))
for i in range(x):
    if(i != 0):
        print(i)
for i in range(1,100):
    if i%2==1 and i%3 != 0 and i%5 != 0:
        print(i)
n=int(input("Enter a number: "))
sum=1
if(n<0):
    print("The number cannot be negative")
else:
    for i in range(1,n+1):
        sum=sum*i

print(sum)
num=int(input("Enter a number: "))
sum1=0
tempnum=0
while num>0:
    tempnum=num%10
    sum1=sum1+tempnum
    num=num//10
print(sum1)

num = int(input("הכנס מספר: "))

if num < 2:
    print("לא ראשוני")
else:
    for i in range(2, num):
        if num % i == 0:
            print("לא ראשוני")
            break
    else:
        print("ראשוני")


