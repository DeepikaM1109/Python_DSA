n=[2,0,2,3,4]
i=0
while(i<=len(n)):
    j=n[i]+i
    if(j>len(n)):
        print("reached")
        break
    elif(j==i):
        print("cant be reached")
        break
    else:
        i=j
        i-=1 
    i+=1

