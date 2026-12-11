#26.12.11

n,m= map(int,input().split())

a=[0]*n

for x in range (m) :
  i, j, k = map(int,input().split())
  for y in range(i-1,j) :
    a[y] = k

print(*a)

