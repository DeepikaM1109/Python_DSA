b=int(input("Balance="))
a=int(input("Amount="))
t=int(input("Types="))
nb=b-a
if(a>=50000):
    print("EXCEEDS MAXIMUM LIMIT")
elif(a%100!=0):
    print("NOT A MULTIPLE OF 100")
elif(t==1 and nb<=500):
    print("INSUFFICIENT BALANCE")
elif(t==2 and a>=25000):
    b=b-25
else:
    print("SUCCESS")
    print("New Balance=",nb)