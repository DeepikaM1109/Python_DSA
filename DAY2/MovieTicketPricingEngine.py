b=200
d=int(input("day="))
t=int(input("time="))
a=int(input("age="))
s=int(input("seat="))
if(d<=4):
    wd=0.2*b
    print("Weekday disc=",wd)
else:
    print("Weekday disc=0.0")
if(a<12 or a>60):
    ad=0.3*b
    print("Age Discount=",ad)
else:
    print("Age Discount=0.0")
b-=ad
if s==1:
    sc=0
    print("Surcharge=",sc)
elif s==2:
    sc=100
    print("Surcharge=",sc)
else:
    sc=250
    print("Surcharge=",sc)
b+=sc
if(sc>500):
    gst=0.18*b
    print("GST=",gst)
else:
    gst=0.12*b
    print("GST=",gst)


