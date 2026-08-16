#  sort() function

lst1=[10, 12, 4, -5, 0, 23, 11]
print(lst1, id(lst1))
# [10, 12, 4, -5, 0, 23, 11] 1499727224832
lst1.sort()
print(lst1, id(lst1))
# [-5, 0, 4, 10, 11, 12, 23] 3132152897536
# - it short the data in ascending order
#  - 

lst1.reverse()
print(lst1, id(lst1))  # reverse order
# [23, 12, 11, 10, 4, 0, -5] 2887935877120


lst1=[10, 12, 4, -5, 0, 23, 11]
print(lst1, id(lst1))
# [10, 12, 4, -5, 0, 23, 11] 2177455505472

lst1.sort(reverse=True)  # reverse  Descending order
print(lst1, id(lst1))
# [23, 12, 11, 10, 4, 0, -5] 2677237432384

lst1=[10, 12, 4, -5, 0, 23, 11]
print(lst1, id(lst1))
# [10, 12, 4, -5, 0, 23, 11] 1403325734912
lst1.sort(reverse=False)  # Ascending order
print(lst1, id(lst1))
# [-5, 0, 4, 10, 11, 12, 23] 1403325734912

# lst1=[10, "RS", 23.45, True, 2+3j]
# lst1.sort()
# TypeError: '<' not supported between instances of 'str' and 'int'