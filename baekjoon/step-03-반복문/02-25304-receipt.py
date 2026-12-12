#26.12.12

x=int(input())
n=int(input())
c=[]

for z in range(n) :
  a,b=map(int,input().split())
  c.append(a*b)
if sum(c) == x :
  print("Yes")
else :
  print("No")
  
