m=int(input("Enter marks :"))
if (m>=90):
    print("A+, Distinction")

elif(m>80 and m<=89):
    print("A, Distinction")

elif(m>70 and m<=79):
    print("B, Pass")

elif(m>60 and m<=69):
    print("C, Pass")

elif(m>50 and m<=59):
    print("D, Pass")

else:
    print("F, Fail")