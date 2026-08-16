# tuple in list

l1=[10,"RS0", (16,17,18), (77,80,76, "OUCET")]
print(l1, type(l1))

# [10, 'RS0', (16, 17, 18), (77, 80, 76, 'OUCET')] <class 'list'>

for val in l1:
    print(val, type(val), type(l1))

# 10 <class 'int'> <class 'list'>
# RS0 <class 'str'> <class 'list'>
# (16, 17, 18) <class 'tuple'> <class 'list'>
# (77, 80, 76, 'OUCET') <class 'tuple'> <class 'list'>

print(l1[2])
# (16, 17, 18)

l1[2]=tuple(sorted(l1[2]))
print(l1,type(l1))
# [10, 'RS0', (16, 17, 18), (77, 80, 76, 'OUCET')] <class 'list'>


l1[2]=tuple(sorted(l1[2]))[::-1]
print(l1,type(l1))
# [10, 'RS0', (18, 17, 16), (77, 80, 76, 'OUCET')] <class 'list'>

# add one more tuple
l1.append(("HYD", "MUM"))
print(l1)
# [10, 'RS0', (18, 17, 16), (77, 80, 76, 'OUCET'), ('HYD', 'MUM')]

