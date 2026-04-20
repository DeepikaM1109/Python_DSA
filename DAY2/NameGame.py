n=input("Enter name: ")
mid=len(n)//2
fh=n[:mid]
sh=n[mid:]

fhr=fh[::-1]
shr=sh[::-1]

r=fhr+shr
print("NN=",r)