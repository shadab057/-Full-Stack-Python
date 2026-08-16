x=123
print(x)
# 123

print(str(x)[::-1])
# 321


x=-123
print(x)
# -123

print(str(x)[1:])
# 123

print(str(x)[1:][::-1])
# 321

print(int(str(x)[1:][::-1]))
# 321

result=(int(str(x)[1:][::-1]))*-1
print(result)
# -321

result=("-"+str(x)[1:][::-1])
print(result)
# -321
