s1={10, 20, 30, 40}
s2={10, 20, 25, 35}
print(s1, type(s1))
# {40, 10, 20, 30} <class 'set'>
print(s2, type(s2))
# {25, 10, 35, 20} <class 'set'>

#  I want to merge s1 and s2 

s3=s1.union(s2)
print(s3, type(s3))
# {35, 40, 10, 20, 25, 30} <class 'set'>
x={"Python", "HTML", "CSS", "JAVASCRIPT"}
y={"cSS", "RESTAPI", "MYSQL"}
z=x.union(y)
print(z, type(z))
# {'cSS', 'MYSQL', 'HTML', 'RESTAPI', 'Python', 'CSS', 'JAVASCRIPT'} <class 'set'>


#  Intersection of two sets

s1={10, 20, 30, 40}
s2={10, 20, 25, 35}
print(s1, type(s1))
# {40, 10, 20, 30} <class 'set'>
print(s2, type(s2))
# {25, 10, 35, 20} <class 'set'>
s3=s1.intersection(s2)
print(s3, type(s3))
# {10, 20} <class 'set'>
s3=s2.intersection(s1)
print(s3, type(s3))
# {10, 20} <class 'set'> same result as above

x={"Python", "HTML", "CSS", "JAVASCRIPT"}
y={"cSS", "RESTAPI", "MYSQL"}       
z=x.intersection(y)
print(z, type(z)) 
# set() <class 'set'> no common element between x and y 

# > difference()

s1={10, 20, 30, 40} 
s2={10, 20, 25, 35}
s3={1,2,"Python"}
s4=s1.union(s2, s3)
print(s4, type(s4))
# {1, 2, 35, 40, 10, 20, 'Python', 25, 30} <class 'set'>

s4=s1.difference(s2,s3)
print(s4, type(s4))
# {40, 30} <class 'set'>

x={"Python", "HTML", "CSS", "JAVASCRIPT"}
y={"cSS", "RESTAPI", "MYSQL"}
z=x.difference(y)
print(z, type(z))
# {'Python', 'HTML', 'JAVASCRIPT'} <class 'set'>    
Z=y.difference(x)
print(Z, type(Z))
# {'MYSQL', 'RESTAPI', 'cSS'} <class 'set'>


# symmetric_difference() method
s1={10, 20, 30, 40}
s2={10, 20, 25, 35} 
s3=s1.symmetric_difference(s2)
print(s3, type(s3))
# {35, 40, 25, 30} <class 'set'>


x={"python","HTML","Django"}
y={"CSS","RestAPI","MYSQL"}
z=x.symmetric_difference(y)
print(z, type(z))
# {'CSS', 'MYSQL', 'HTML', 'python', 'Django', 'RestAPI'} <class 'set'>

#  update()
s1={10, 20, 30, 40}
s2={10, 20, 25, 35}
s3=s1.update(s2)
print(s3, type(s3))
# None <class 'NoneType'>
print(s1, type(s1))
# {40, 10, 20, 30, 25, 35} <class 'set'>

# s3=s1.union(s2)
# print(s3, type(s3))
# {35, 40, 10, 20, 25, 30} <class 'set'>

x={10, 20}
y={10, 20}
x.update(y)
print(x, type(x))
# {10, 20} <class 'set'>  # no change in x because
# both x and y are same sets

s1=set()
s1.update({10,20,30,"A"})
print(s1, type(s1))
# {10, 20, 30, 'A'} <class 'set'>


x={10, 20, 30}
y={10, 20, 40}
x.update(y)
print(x, type(x))


# > symmetric_difference_update()

s1={10, 20, 30, 40}
s2={10, 20, 25, 35}
s1.symmetric_difference_update(s2)
print(s1, type(s1))
# {35, 40, 25, 30} <class 'set'>

s1={10, 20, 30, 40, 50, 60, 70}
print(s1, type(s1))
# {50, 20, 70, 40, 10, 60, 30} <class 'set'>

# del s1[1:4]
#         ~~^^^^^
# TypeError: 'set' object does not support item deletion

