def circle(radius):
    hikef = 2 * 3.14 * radius
    area = 3.14 * radius * radius
    return hikef, area
def Atzeret(num):
    sum=0
    for i in range(1,num):
        sum=sum*i
    return sum
def Sumnum(num):
    sum=0
    while(num>0):
        sum=sum+num%10
        num=num//10
    return sum
def compare(n):
    num = n
    reversed_num = 0

    while n > 0:
        reversed_num = reversed_num * 10 + (n % 10)
        n //= 10

    if reversed_num < num:
        return 1
    elif reversed_num == num:
        return 0
    else:
        return -1
