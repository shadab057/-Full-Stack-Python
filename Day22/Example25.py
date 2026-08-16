s1 = {10,20,30,40,50,10,20}
print(s1, type(s1))
# {50, 20, 40, 10, 30} <class 'set'>

s2 ={"Python", "HTML", "CSS", 23, 45.78, "True"}
print(s2,type(s2))
# {'True', 'CSS', 23, 'HTML', 'Python', 45.78} <class 'set'>

# print(s2[0]) # TypeError: 'set' object is not subscriptable
# print(s2[0:4]) # TypeError: 'set' object is not subscriptable

s3={True, 10, 'RS', 34.56}
print(s3, type(s1), id(s1))  
# {True, 10, 34.56, 'RS'} <class 'set'> 1720211915936

# s1[0] = False
# print(s1)
# TypeError: 'set' object does not support item assignment

s3.add(2+3j)
print(s3, type(s3), id(s3))

# 

s1 = set()
print(s1, type(s1))

# set() <class 'set'>
print(len(s1)) # 0

lst1=[10, 20, 30, 10, 20, 10]
print(lst1, type(lst1))
# [10, 20, 30, 10, 20, 10] <class 'list'>

s1=set(lst1)
print(s1, type(s1))
# {10, 20, 30} <class 'set'>

s1= "MISSISSIPPI"
s1=set(s1)
print(s1, type(s1))
# {'S', 'P', 'I', 'M'} <class 'set'>


s1 = {10, "Rossum", 34.56}
print(s1, type(s1), id(s1))
# {10, 34.56, 'Rossum'} <class 'set'> 1879256818496
s1.add("Python")
print(s1, type(s1), id(s1))
# {'Python', 10, 34.56, 'Rossum'} <class 'set'> 1879256818496
s1.add(34.67)
print(s1, type(s1), id(s1))
# {34.67, 34.56, 10, 'Python', 'Rossum'} <class 'set'> 1879256818496

s1=set()
print(s1, type(s1), id(s1)) 
s1.add(100)
s1.add("Travis")
s1.add(True)
s1.add(34.67)
print(s1, type(s1), id(s1))
# {True, 34.67, 100, 'Travis'} <class 'set'> 1879256818496

