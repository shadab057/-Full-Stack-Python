lst = [10, 20, 30, 40, 10, 5, 60, 10, 20, 10]
print(lst, type(lst), id(lst))

for index, value in enumerate(lst):
    print(index, "---->", value) 
# 0 ----> 10
# 1 ----> 20
# 2 ----> 30
# 3 ----> 40
# 4 ----> 10
# 5 ----> 5
# 6 ----> 60
# 7 ----> 10
# 8 ----> 20
# 9 ----> 10

for index, value in enumerate(lst):
    if value == 10:
        print(index, "Index of 10 is:", value)
# 0 Index of 10 is: 10
# 4 Index of 10 is: 10
# 7 Index of 10 is: 10
# 9 Index of 10 is: 10

for index, value in enumerate(lst):
    if value == 20:
        print(index, "index of 20 is:", value)
# 1 index of 20 is: 20
# 8 index of 20 is: 20     

s="MISSISSIPPI"
for index, value in enumerate(s):
    print(index, "---->", value)
# 0 ----> M
# 1 ----> I
# 2 ----> S
# 3 ----> S
# 4 ----> I
# 5 ----> S
# 6 ----> S
# 7 ----> I
# 8 ----> P
# 9 ----> P
# 10 ----> I    

for index, value in enumerate(s):
    if value == "I":
        print(index, "Index of I is:", value)

# 1 Index of I is: I
# 4 Index of I is: I
# 7 Index of I is: I
# 10 Index of I is: I