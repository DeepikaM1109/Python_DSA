n=[2,1,5,4,7,3]
sellmax=max(n)
buymin=min(n)
for i in range(len(n)):
    if n[i]==sellmax:
        s=i
        break
for i in range(len(n)):
    if n[i]==buymin:
        b=i
        break
if(s>b):
    profit=n[s]-n[b]
    print("Profit is ",profit)
else:
    print("No Profit")
