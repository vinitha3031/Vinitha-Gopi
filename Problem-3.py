a=int(input("Enter a:"))
ans=[]
b=0
temp=a
if a%2==0:
    temp=a-1
while temp:
    ans.append(b+1)
    b+=2
    temp-=1
print(ans)
