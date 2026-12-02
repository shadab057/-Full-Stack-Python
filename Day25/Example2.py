d1={10:"Python", 20:"Django", 30:"c++",40:"C" }
print(d1,type(d1))
# {10: 'Python', 20: 'Django', 30: 'c++', 40: 'C'} <class 'dict'>

dit=d1.items()
print(dit,type(dit))
# dict_items([(10, 'Python'), (20, 'Django'), (30, 'c++'), (40, 'C')]) <class 'dict_items'>

for its in dit:
    print(its, type(its))
# (10, 'Python') <class 'tuple'>
# (20, 'Django') <class 'tuple'>
# (30, 'c++') <class 'tuple'>
# (40, 'C') <class 'tuple'>

for kv in d1.items():
    print(kv, type(kv)) 
# (10, 'Python') <class 'tuple'>
# (20, 'Django') <class 'tuple'>
# (30, 'c++') <class 'tuple'>
# (40, 'C') <class 'tuple'>

for k, v in d1.items():
    print(k, "--->", v)
# 10 ---> Python
# 20 ---> Django
# 30 ---> c++
# 40 ---> C