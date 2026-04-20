d=int(input("Distance="))
m=int(input("Mileage="))
fp=int(input("Fuel Price="))
t=int(input("Toll="))
dw=int(input("Daily Wage="))
b=int(input("Budget="))
nod=ceil(d/500)
fc=(d/m)*fp
dc=dw*nod
ttc=fc+t+dc
print("Total cost=",ttc)
if(ttc>b):
    x=ttc-b
    print("OVER budget by ",x)
else :
    y=b-ttc
    print("Within Budget with savings ",y)