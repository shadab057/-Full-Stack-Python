# >>> a=10
# >>> print(a,type(a))
# 10 <class 'int'>

# >>> t=tuple(a)
# TypeError: 'int' object is not iterable

# >>> t=tuple(12.34)
# TypeError: 'float' object is not iterable

# >>> a=10
# >>> print(a,type(a))
# 10 <class 'int'>

# >>> t=tuple(a,)
# TypeError: 'int' object is not iterable

# >>> t=tuple([a])
# >>> print(t,type(t))
# (10,) <class 'tuple'>

# >>> t=tuple((a))
# # TypeError: 'int' object is not iterable