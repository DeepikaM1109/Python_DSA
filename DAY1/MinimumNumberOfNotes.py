#minimum notes to be given to customer
c=int(input("Enter the Change to be given :"))
notes=[100,50,20,10,5,2,1]

for i in notes:
    if c>=i:
        count=c//i
        print(i,":", count)
        c=c%i