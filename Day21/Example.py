lst=[10,20,30,20,10,40,10,20,10,5]
print(lst)
# [10, 20, 30, 20, 10, 40, 10, 20, 10, 5]

# find the element which occurened Max times

print(max(lst)) 
# 40

mv=max(lst,key=lst.count)
print(mv)
# 10



