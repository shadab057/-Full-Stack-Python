# count()

lst=[10,20,30,40,10,50,60,10,20,10,20,30,40,20]
print(lst,type(lst))
# [10, 20, 30, 40, 10, 50, 60, 10, 20, 10, 20, 30, 40, 20] <class 'list'>

print(lst.count(10))
# 4
print(lst.count(20))
# 4
print(lst.count(160))
# 0 

print([].count(10))
# 0

# print(list.count(100))
# 0

s="MISSISSIPPI"
lst=list(s)
print(lst.count("S"))
print(lst.count("I"))
print(lst.count("M"))
print(lst.count("P"))
# 4
# 4
# 1
# 2

print(list("NISSON").count("S"))
# 2

print(["ABRAKANDABRA"].count("A"))
# 0

print(["A", "B", "R", "A", "K", "A", "D", "A", "B", "R", "A"].count("A"))
# 5


print(list(["ABRAKANDABRA"][0]).count("R"))
# 2

print(["ABRAKANDABRA"][0])
# ABRAKANDABRA




