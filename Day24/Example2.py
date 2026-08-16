s1={10, 2030, 40, 50, 10}
print(s1, type(s1))
# {40, 10, 50, 2030} <class 'set'>

fs=frozenset(s1)
print(fs, type(fs))
# frozenset({40, 10, 50, 2030}) <class 'frozenset'>

s2={10, "RS", 34.56, True, 2+3j}
print(s2, type(s2))
# {True, 34.56, 'RS', 10, (2+3j)} <class 'set'>

l1=[10, 20, 30, 40]
fs=frozenset(l1)
print(fs, type(fs))
# frozenset({40, 10, 20, 30}) <class 'frozenset'>

s="MISSIPPI"
print(s, type(s))
# MISSIPPI <class 'str'>

fs=frozenset(s)
print(fs, type(fs))
# frozenset({'M', 'I', 'S', 'P'}) <class 'frozenset'>

fs=frozenset({50, 20, 40, 10, 30})
print(fs, type(fs))
# frozenset({40, 10, 50, 20, 30}) <class 'frozenset'>

fs=frozenset(range(10, 30, 5))
print(fs, type(fs))
# frozenset({10, 15, 20, 25}) <class 'frozenset'>

# print(fs[0]) # TypeError: 'frozenset' object is not subscriptable

print(fs[0])=100 # SyntaxError: cannot assign to function call here. Maybe you meant '==' instead of '='?





# ----------------------------
s1={20,30,-3,-0,-1}
print(s1, type(s1), id(s1))
# {0, 20, -1, -3, 30} <class 'set'> 2956388058272

s2=s1.copy()
print(s2, type(s2), id(s2))
# {0, 20, -1, -3, 30} <class 'set'> 1819804915904

s1.add(-12)
s2.add(34)
print(s1, type(s1), id(s1))
# {0, 20, -12, -1, -3, 30} <class 'set'> 1990439847072
print(s2, type(s2), id(s2))
# {0, 34, 20, -1, -3, 30} <class 'set'> 2440056166592

