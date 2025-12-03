a=list(map(int,input("Enter list:")).split())
h={1:0,2:0,3:0,4:0,5:0,6:0,7:0,8:0,9:0}
for i in a:
    for j in range(1,10):
        if i%j==0:
            h[j]+=1
print(h) 