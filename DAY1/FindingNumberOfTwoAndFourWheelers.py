#input: vehicles and wheels  & output : numof bikes and numofcars
w=int(input("Enter number of wheels ="))
v=int(input("Enter number of vehicles ="))

fw=(w-(2*v))/2
print("Number of 4 wheelers=",fw)
tw=v-fw
print("Number of 2 wheelers=",tw)