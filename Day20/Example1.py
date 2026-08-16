# copy() - immutable object


lst1 = [100, "Rs"]
print(lst1, type(lst1), id(lst1))
# [100, 'Rs'] <class 'list'> 3122489417728
lst2= lst1.copy()  # shallow copy
print(lst2,type(lst2), id(lst2))
# [100, 'Rs'] <class 'list'> 3122489418496

lst1.append("Python")
lst2.insert(0,"NL")
print(lst1,type(lst1), id(lst1))

# [100, 'Rs', 'Python'] <class 'list'> 1870002348032

print(lst2,type(lst2),id(lst2))
# ['NL', 100, 'Rs'] <class 'list'> 2615910547520

# Deep copy
lst1 = [100, "RS"]
print (lst1, type(lst1), id(lst1))
# [100, 'RS'] <class 'list'> 2071696883968
lst2=lst1
print(lst2, type(lst2), id(lst2))
# [100, 'RS'] <class 'list'> 1965231358208

lst1.append("Python")
print(lst1, type(lst1), id(lst1))
# [100, 'RS', 'Python'] <class 'list'> 1699191243008 
lst1.insert(1, "Guido")
print(lst1, type(lst1), id(lst1))
# [100, 'Guido', 'RS', 'Python'] <class 'list'> 2200270651648

print(lst2, type(lst2), id(lst2) )
# [100, 'Guido', 'RS', 'Python'] <class 'list'> 2611098796288

lst2.remove("RS")
print(lst1, type(lst1), id(lst1))
# [100, 'Guido', 'Python'] <class 'list'>

