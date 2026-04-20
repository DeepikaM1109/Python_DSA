n=5
for i in range(5):
    for j in range(0,i):
        print("*\t",end="")
    for j in range(0,2*(n-i)):
       print(" \t",end="")
    for j in range(0,i):
        print("*\t",end="")
    print()
for i in range(n,0,-1):
    for j in range(i):
        print("*\t",end="")
    for j in range(0,2*(n-i)):
        print(" \t",end="")
    for j in range(i):
        print("*\t",end="")
    print()
    
    