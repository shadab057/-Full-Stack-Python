# remove () 
s1={10, "Rs", 34.56,True,2+3j}
print(s1, type(s1))

# {True, 34.56, 10, (2+3j), 'Rs'} <class 'set'> 

s1.remove(10)
print(s1, type(s1), id(s1))

# {True, 34.56, 'Rs', (2+3j)} <class 'set'> 2513241883808

s1.remove(34.56)
print(s1, type(s1), id(s1))
# {True, 'Rs', (2+3j)} <class 'set'> 2513241883808

# s1.remove(100)
# print(s1, type(s1), id(s1)) 
# KeyError: 100  why ?  because set allow only uniques values .

# s=set()
# s.remove(100)
# print(s, type(s), id(s))
# # KeyError: 100

# set.remove(12.34)
# TypeError: descriptor 'remove' for 'set' objects doesn't apply to a 'float' object




# discard()
s1={10, "Rs", 34.56, True, 2+3j}
print(s1, type(s1))
# {'Rs', True, 34.56, 10, (2+3j)} <class 'set'>

s1.discard(10)
print(s1, type(s1), id(s1))
# {True, 34.56, 'Rs', (2+3j)} <class 'set'> 2709900187840

s1.discard(34.56)
print(s1, type(s1), id(s1))
# {True, 'Rs', (2+3j)} <class 'set'> 2709900187840

s1.discard(100)  # no key error comes
print(s1, type(s1), id(s1))
# {True, 'Rs', (2+3j)} <class 'set'> 2709900187840

set().discard(100) # no key error comes
print(set().discard(100)) 
# None

# pop()
s1={10, "Rs", 34.56, True, 2+3j}
s1.pop()
print(s1, type(s1), id(s1))
# {34.56, 'Rs', 10, (2+3j)} <class 'set'> 2709900187840
# any arbitrary element is removed from the set and it is not possible to predict which element will be removed.

s1.pop()
print(s1, type(s1), id(s1)) 
# {10, (2+3j), 'Rs'} <class 'set'> 2709900187840

s1.pop()
print(s1, type(s1), id(s1))     
# {(2+3j), 'Rs'} <class 'set'> 2709900187840
s1.pop()
print(s1, type(s1), id(s1))
# {'Rs'} <class 'set'> 2709900187840
s1.pop()
print(s1, type(s1), id(s1))
# key error comes because set is empty now
# set.pop()
# KeyError: 'pop from an empty set'

s2={10, 20, 30, 40, 50, 60, 70}
print(s2, type(s2), id(s2))
# {50, 20, 70, 40, 10, 60, 30} <class 'set'> 2709900187840
s2.pop()    
print(s2, type(s2), id(s2))
# {20, 70, 40, 10, 60, 30} <class 'set'> 2709900187840 



s1={10, "Rs", 34.56, True, 2+3j}
print(s1, type(s1), id(s1))
# {'Rs', True, 34.56, 10, (2+3j)} <class 'set'> 2709900187840
print(len(s1))
# 5

s1.clear()
print(s1, type(s1), id(s1))
# set() <class 'set'> 2709900187840 
print(len(s1))
# 0
print(s1.clear())
# None  
print(set().clear())
# None


# isdisjoint()

s1={10, 20, 30, 40}
s2={15, 25,35}
s3={15, 10, 56}
print(s1.isdisjoint(s2))
# True
print(s1.isdisjoint(s3))
# False

s1=set()
s2=set()
print(s1.isdisjoint(s2))
# True
print(set().isdisjoint(set()))
# True
print(set().isdisjoint({10,20,30}))
# True

# > issuperse()  > issubset()
# s1={10, 20, 30, 40}    issuperse()
# s2={10, 20}    issubset()
print(s1, type(s1))
# {40, 10, 20, 30} <class 'set'>
print(s2, type(s2))
# {10, 20} <class 'set'>    

print(s1.issuperset(s2))
# True
print(s2.issuperset(s1))
# False

s1={10, 20, 30, 40}
s2={10, 20, 35, 45}
print(s1.issuperset(s2))

s1={10, 20, 30, 40}
s2={10, 20, 30, 40, 50, 60, 70}
print(s1)
# {40, 10, 20, 30}
print(s2)
# {50, 20, 70, 40, 10, 60, 30}
print(s1.issubset(s2))
# True
s3={10, 20, 35, 45, 67}
print(s1.issubset(s3))
# False

print(s2.issubset(s1))
# False


print(set().issubset(set()))
# True

print(set().issubset({10, 20, 30}))
# True

print({10, 20, 30, 40}.issubset(set()))
# False





