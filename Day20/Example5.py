# extent()

lst1 = [10, 20, 30, 40]
lst2 = ["Rs", "TR", "SR"]
print(lst1, id(lst1))
# [10, 20, 30, 40] 2152965169152
print(lst2, id(lst2))
# ['Rs', 'TR', 'SR'] 2152965317888

lst1.extend(lst2)
print(lst1)
# [10, 20, 30, 40, 'Rs', 'TR', 'SR']
lst2.extend(lst1)
print(lst2)
# ['Rs', 'TR', 'SR', 10, 20, 30, 40, 'Rs', 'TR', 'SR']

lst1 = [10, 20, 30, 40]
lst2 = ["Rs", "TR", "SR"]
lst1.append(lst2)
print(lst1)
# [10, 20, 30, 40, ['Rs', 'TR', 'SR']]  inner list

