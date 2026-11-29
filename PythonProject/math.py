import math

a=int(input())
b=int(input())
a=math.pow(a,2)
b=math.pow(b,2)
c=a+b
c=math.sqrt(c)
print(c)

num=float(input())
c=num%1
if c>0.5:
    print(math.ceil(num))
else:
    print(math.floor(num))

a=int(input())
b=int(input())
c=int(input())
if a+b>c or a+c>b or b+c>a:
  hikef=a+b+c
  print(hikef)
  hikef=hikef/2
  shetach=(hikef * (hikef-a) * (hikef-b) * (hikef-c))
  shetach=math.sqrt(shetach)
  print(shetach)
