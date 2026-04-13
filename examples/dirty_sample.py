def p(a,b):
 x = a + b
 print("total", x)
 return x

def calc(l):
 res = 0
 for i in l:
  res = res + i
 return res

data = [1,2,3,4,5]
print(p(10,20))
print(calc(data))
