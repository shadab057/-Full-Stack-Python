d1={10:"Python", 20:"Django", 30:"c++",40:"C" }
print(d1,type(d1))
# {10: 'Python', 20: 'Django', 30: 'c++', 40: 'C'} <class 'dict'>

ks=d1.keys()
print(ks,type(ks))  
# dict_keys([10, 20, 30, 40]) <class 'dict_keys'>

for k in ks:
    print(k)
# Output:
# 10
# 20
# 30
# 40

for k in d1.keys():
    print(k)
# 10
# 20
# 30
# 40
# 10
# 20
# 30
# 40    


