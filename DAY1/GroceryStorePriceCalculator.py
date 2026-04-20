item=input("Item:")
quantity=int(input("Quantity:"))
ppu=float(input("Price:"))
ms=bool(input("Membership status:"))
st=quantity*ppu
print("Subtotal=",st)
if(ms):
    d=0.1*st
    print("Discount=",d)
    np=st-d
    if(np>500):
        gst=0.05*np
        print("GST=",gst)
    else:
        gst=0.12*np
        print("GST=",gst)
else:
    print("Discount=0")
print("Total:",np+gst)


