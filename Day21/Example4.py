#  tuple count () function

t1=(10,20,30,40,50,60,10,10,20,30,10)
print(t1, type(t1))
# (10, 20, 30, 40, 50, 60, 10, 10, 20, 30, 10) <class 'tuple'>

print(t1.count(10))
# 4

print(t1.count(20))
# 2



for index, val in enumerate(t1):
    print(index,"--->", val)
# 0 ---> 10
# 1 ---> 20
# 2 ---> 30
# 3 ---> 40
# 4 ---> 50
# 5 ---> 60
# 6 ---> 10
# 7 ---> 10
# 8 ---> 20
# 9 ---> 30
# 10 ---> 10


t1=(10,20,30,40,50,60,10,10,20,30,10)
print(max(t1))
# 60

max_freq = max(t1,key=t1.count)
print(max_freq)
# 10
