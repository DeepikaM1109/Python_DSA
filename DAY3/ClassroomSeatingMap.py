row=3
col=3
print("Enter seats empty or not")
a=[[1,0,1],[0,0,1],[1,1,1]]
rows=[0]
oc=0
ec=0
for i in range(row):
    for j in range(col):
        if(a[i][j]==0):
            ec+=1
            
        else:
            oc+=1
print("Occupied =",oc)
print("Empty=",ec)
        