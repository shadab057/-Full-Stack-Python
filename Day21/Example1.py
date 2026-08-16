lst=[10,"RS",[15,17,19],[79,66,80],"OUCET"]
print(lst)
# [10, 'RS', [15, 17, 19], [79, 66, 80], 'OUCET']

for val in lst:
    print(val, type(val),type(lst))
  # 10 <class 'int'> <class 'list'>
# RS <class 'str'> <class 'list'>
# [15, 17, 19] <class 'list'> <class 'list'>
# [79, 66, 80] <class 'list'> <class 'list'>
# OUCET <class 'str'> <class 'list'>

print(lst[2])
# [15, 17, 19]
print(lst[3])
# [79, 66, 80]

print(lst[-3])
# [15, 17, 19]

print(lst[-2])
# [79, 66, 80]

# inner list output concept
print(lst[2][1])
# 17

print(lst[2][-2])
# 17

# i want to change 17 to 14
lst[2][1]=14
print(lst[2][1])
# 14

print(lst)
# [10, 'RS', [15, 14, 19], [79, 66, 80], 'OUCET'] 

print(lst[-2][-2:]) # slicing method
# [66, 80]


lst[-2][-2:] = [65,75]
print(lst)
# [10, 'RS', [15, 14, 19], [79, 65, 75], 'OUCET']    

# append the vale 

lst[2].append(18)
lst[3].insert(1,74)
print(lst)

# [10, 'RS', [15, 14, 19, 18], [79, 74, 65, 75], 'OUCET']

lst[2].sort()
print(lst[2])
# [14, 15, 18, 19]

lst[-2].sort(reverse=True)
print(lst[-2])
# [79, 75, 74, 65]

#  remove element
del lst[::2]
print(lst)
# ['RS', [79, 75, 74, 65]]

lst = [10, 'RS', [15, 14, 19, 18], [79, 74, 65, 75], 'OUCET']
print(lst)
# [10, 'RS', [15, 14, 19, 18], [79, 74, 65, 75], 'OUCET']

del lst[2][::2]
print(lst)
# [10, 'RS', [14, 18], [79, 74, 65, 75], 'OUCET'] 

del lst[-2][1::2]
print(lst)
#  [10, 'RS', [14, 18], [79, 65], 'OUCET']



