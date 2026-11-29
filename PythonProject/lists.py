from stringprep import in_table_d1

list1 = [2, 55, 5, -10, 43, 12, -70, 208, 60, 11]
sum=0
x=0
for item in list1:
    sum=sum+item

x=sum/10
cnt1=0
cnt2=0
for item in list1:
    if item > x:
        cnt1+=1
    else:
        cnt2+=1
print(x)
print(cnt1)
print(cnt2)

list2 = [44 , -3 , 5 , 2 , 12 , 66 , -3 , 44, 2 , 5]
cnt3=0
max_cnt=0
for item in list2:
    if item>0:
        cnt3+=1
    elif cnt3>max_cnt and item<0:
        max_cnt=cnt3
        cnt3=0

print(max_cnt)




