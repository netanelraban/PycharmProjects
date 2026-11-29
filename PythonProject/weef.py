

st="kbbaq"
k = "j"
def isin(k, st):
    if len(st) == 1:
        return st==k
    if st[0] == k:
        return True
    return isin(k, st[1:])

print(isin(k, st))

def ishola(n):
    temp=n%10
    if temp>m:
         return False
    ishola(n//10,temp)
    return True
print(ishola(125))


