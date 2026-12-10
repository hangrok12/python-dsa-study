#26.12.10
# 45분 빠르게 알람 설정 - 0이 되면 60에서 빼고 시간 -1을 한다.

h, m = map(int,input().split())

m = m - 45
if m < 0 :
  h = h - 1
  m = 60 + m
  if h < 0 : # 00시 일 때 특수성
    h = 23
    print(h, m)
  else :
    print(h, m)
else :
  print(h, m)
