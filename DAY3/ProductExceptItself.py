n=[1,2,3,4]
l=len(n)
res=[1]*l
for i in range(l):
    for j in range(l):
        if n[i]!=n[j]:
            res[i]*=n[j]
print(res)