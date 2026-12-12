#26.12.12

n=int(input())
a=[" "]*n
for x in range(n) :
  a[n-1-x]="*"
  print("".join(a))
