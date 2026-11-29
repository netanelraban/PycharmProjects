def reshima(lst):
    lst2=[]
    for item in lst:
        if item<0:
            lst2.append(item)
    for item in lst:
        if item>0:
            lst2.append(item)

    return lst2

print(reshima([5,6,-8,9,-3,3,4,-5,6]))
