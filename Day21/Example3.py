#  tuple  

t1=(10,20, 30, 40, 10, 20, 50, 60)
print(t1, type(t1))
# (10, 20, 30, 40, 10, 20, 50, 60) <class 'tuple'>

t2=(10, "Rs", 34.56, "Python", True, 2+3j)
print(t2, type(t2))
# (10, 'Rs', 34.56, 'Python', True, (2+3j)) <class 'tuple'>

print(t2[0])
# 10

print(t2[-1])
# (2+3j)

print(t2[2])
# 34.56

print(t2[-3])
# Python

t2=(10, "Rs", 34.56, "Python", True, 2+3j)
print(t2, type(t2))
# (10, 'Rs', 34.56, 'Python', True, (2+3j)) <class 'tuple'>

print(t2[1])
# Rs

# t2[1]="Rossum"
# print(t2)
# TypeError: 'tuple' object does not support item assignment

l1=[10, "Rs", 34.56]
print(l1,type(l1))
# [10, 'Rs', 34.56] <class 'list'>

t1=tuple(l1)
print(t1, type(t1))
# (10, 'Rs', 34.56) <class 'tuple'>

# t1[0]=200
# print(t1) 
# TypeError: 'tuple' object does not support item assignment

s= "MISSISSIPPI"
t1=tuple(s)
print(t1, type(t1))
# ('M', 'I', 'S', 'S', 'I', 'S', 'S', 'I', 'P', 'P', 'I') <class 'tuple'>

# t1[0]="W"
# print(t1)
# TypeError: 'tuple' object does not support item assignment


t2=10,20,30,40,50 # also tuple
print(t2, type(t2))

# (10, 20, 30, 40, 50) <class 'tuple'>

t3=100
print(t3,type(t3))
# 100 <class 'int'>

t4=100,
print(t4,type(t4))
# (100,) <class 'tuple'>

x=(10)
print(x,type(x))
# 10 <class 'int'>


x=(10,)
print(x,type(x))
# (10,) <class 'tuple'>

y=("KVR",)
print(y,type(y))
# ('KVR',) <class 'tuple'>

t1=tuple()
print(t1,type(t1), len(t1))
# () <class 'tuple'> 0

t2=()
print(t2, len(t1))
# () 0

t1= (10,"Rs", 23.45)
print(t1)
# (10, 'Rs', 23.45)

# t1.append(100)
# AttributeError: 'tuple' object has no attribute 'append'


