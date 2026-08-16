# - Case-1: It is Not possible to define one set in another set bcoz sets are unhashable 
# s1={10,"Rs", {16, 18,17}, {77, 67, 78}, "OUCET"}
# print(s1)
# TypeError: unhashable type: 'set'

# Case-2: It is Not possible to define one list in another set bcoz lists are unhashable type (Not Possible to apply indexing + Not possible to Modify)
# s1={10,"Rs", [16, 18,17], [77, 67, 78], "OUCET"}
# print(s1)
# TypeError: unhashable type: 'list'

# Case-3: It is possible to define one tuple in another set becoause tuples are immutable type (Possible to apply indexing + Not possible to Modify)
# s1={10,"Rs", (16, 18,17), ((77, 67, 78)), "OUCET"}
# print(s1)
# {(77, 67, 78), 10, 'OUCET', (16, 18, 17), 'Rs'}

t1=(10, "Rs",{16, 18, 17}, {77, 67, 78}, "OUCET")
print(t1)
# (10, 'Rs', {16, 17, 18}, {67, 77, 78}, 'OUCET')
t1[2].add(19)
print(t1)
# (10, 'Rs', {16, 17, 18, 19}, {67, 77, 78}, 'OUCET')
t1[-2].remove(77)
print(t1)
# (10, 'Rs', {16, 17, 18, 19}, {67, 78}, 'OUCET')

# It is possible to define one set in another list because list are mutable and allows us to locate set objects by using indices. 

lst=[10, "Rs", {16, 18, 17}, {77, 67, 78}, "OUCEt"]
print(lst)
# [10, 'Rs', {16, 17, 18}, {67, 77, 78}, 'OUCEt']
lst[2].add(19)
print(lst)
# [10, 'Rs', {16, 17, 18, 19},  