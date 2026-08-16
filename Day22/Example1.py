t1=(10,"Rs",(16,18,17), (67,80,78), "OUCET")
print(t1, type(t1))
# (10, 'Rs', (16, 18, 17), (67, 80, 78), 'OUCET') <class 'tuple'>

# list in tuple 
t1=(10,"Rs",[16,18,17], [67,80,78], "OUCET")
print(t1, type(t1))

# (10, 'Rs', [16, 18, 17], [67, 80, 78], 'OUCET') <class 'tuple'>

for val in t1:
    print(val, type(val), type(t1))

# 10 <class 'int'> <class 'tuple'>
# Rs <class 'str'> <class 'tuple'>
# [16, 18, 17] <class 'list'> <class 'tuple'>
# [67, 80, 78] <class 'list'> <class 'tuple'>
# OUCET <class 'str'> <class 'tuple'>

# add an element 
t1[2].append(19)
t1[3].insert(1,77)
print(t1, type(t1))
# (10, 'Rs', [16, 18, 17, 19], [67, 77, 80, 78], 'OUCET') <class 'tuple'>

# sort the data
t1[2].sort()
t1[-2].sort(reverse=True)
print(t1,type(t1))
# (10, 'Rs', [16, 17, 18, 19], [80, 78, 77, 67], 'OUCET') <class 'tuple'>

# print(t1.pop(2))
# AttributeError: 'tuple' object has no attribute 'pop'

# del t1[2]
# print(t1)

# TypeError: 'tuple' object doesn't support item deletion

del t1[2] [1:3]
print(t1, type(t1))
# (10, 'Rs', [16, 19], [80, 78, 77, 67], 'OUCET') <class 'tuple'>

