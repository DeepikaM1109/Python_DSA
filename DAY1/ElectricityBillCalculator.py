
u=int(input("Enter the units consumed : "))
if(u<=100):
    print("Bill =",u*1.50)
elif(u<=200):
    a=u-100
    b=(100*1.50)+(a*2.50)
    print("Bill =",b)
else:
    a=u-200
    b=(100*1.50)+(100*2.50)+(a*4)
    print("Bill =",b)