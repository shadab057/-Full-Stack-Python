d1={10:"Python", 20:"Django", 30:"c++",40:"C" }
print(d1,type(d1))
# {10: 'Python', 20: 'Django', 30: 'c++', 40: 'C'} <class 'dict'>

vs=d1.values()
print(vs,type(vs))  
# dict_values(['Python', 'Django', 'c++', 'C']) <class 'dict_values'>

for v in vs:
    print(v)
# Output:   
# Python
# Django
# c++
# C


for v in d1.values():
    print(v)    
# Python
# Django
# c++
# C