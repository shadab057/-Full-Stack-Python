t1=(10,"Rs",(16,18,17), (67,80,78), "OUCET")
print(t1, type(t1))
# (10, 'Rs', (16, 18, 17), (67, 80, 78), 'OUCET') <class 'tuple'>

for val in t1:
    print(val,type(val),type(t1))

# 10 <class 'int'> <class 'tuple'>
# Rs <class 'str'> <class 'tuple'>
# (16, 18, 17) <class 'tuple'> <class 'tuple'>
# (67, 80, 78) <class 'tuple'> <class 'tuple'>
# OUCET <class 'str'> <class 'tuple'>


# indexing  
print(t1[0]) # 10
print(t1[1]) # Rs
print(t1[2]) # (16, 18, 17)
print(t1[-2]) # (67, 80, 78)

# slicing 
print(t1[0:3])
# (10, 'Rs', (16, 18, 17))

print(t1[2:4])
# ((16, 18, 17), (67, 80, 78))

print(t1[2].index(16))
# 0
print(t1[2].index(18))
# 1





