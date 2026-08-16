matrix1=[[10,20,30], [40,50,60],[70,80,90]]
for row in matrix1:
    print(row)

# [10, 20, 30]
# [40, 50, 60]
# [70, 80, 90] 

matrix2=[[1,2,3], [4,5,6],[7,8,9]]
for row in matrix2:
    print(row)

# [1, 2, 3]
# [4, 5, 6]
# [7, 8, 9]

matrix3=matrix1+matrix2
print(matrix3, type(matrix3))

# [[10, 20, 30], [40, 50, 60], [70, 80, 90], [1, 2, 3], [4, 5, 6], [7, 8, 9]] <class 'list'>