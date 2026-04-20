def so(m,r,c):
    right=c-1

    while top<=bottom and left<=right:
        for i in range(left,right+1):
            print(m[top][i],end=" ")
            top+=1
        for i in range(top,bottom+1):
            print(m[i][right],end=" ")
        right=-1

        if top<=bottom:
            for i in range(right,left-1):
                print(m[bottom][i],end=" ")
        bottom=-1
        if left<=right:
            for i in range(bottom,top,-1,-1):
                print(m[i][left],end=" ")
            left+=1



r=3
c=3

m=[[1,2,3],[4,5,6],[7,8,9]]
# 1 2 3 6 9 8 7 4 5
# print("Enter the matrix")
# m=[tuple(map(int(input().split()))) for _ in range(m)]
# print(m)
so(m,r,c)

