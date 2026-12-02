d1 = {"sno": 10, "name": "RS", "IM": {"cm": 17, "os": 16, "py": 19}, "EM": {"cm": 67, "os": 78, "py": 66}, "cname": "OUCET"}
print(d1,type(d1))

# {'sno': 10, 'name': 'RS', 'IM': {'cm': 17, 'os': 16, 'py': 19}, 'EM': {'cm': 67, 'os': 78, 'py': 66}, 'cname': 'OUCET'} <class 'dict'>

for kv in d1.items():
    print(kv)
# # ('sno', 10)
# ('name', 'RS')
# ('IM', {'cm': 17, 'os': 16, 'py': 19})
# ('EM', {'cm': 67, 'os': 78, 'py': 66})
# ('cname', 'OUCET')

for k, v in d1.items():
    print(k, "-->", v,"-->", type(v), "-->",type(d1))
# sno --> 10 --> <class 'int'> --> <class 'dict'>
# name --> RS --> <class 'str'> --> <class 'dict'>
# IM --> {'cm': 17, 'os': 16, 'py': 19} --> <class 'dict'> --> <class 'dict'>
# EM --> {'cm': 67, 'os': 78, 'py': 66} --> <class 'dict'> --> <class 'dict'>
# cname --> OUCET --> <class 'str'> --> <class 'dict'>

d1["sno"]
print(d1.get("sno"))
# 10

print(d1["IM"])
# {'cm': 17, 'os': 16, 'py': 19}

40  