#  reverse() function

lst=[10, 20, 15, 12, 6, 17]
print(lst, id(lst))
# [10, 20, 15, 12, 6, 17] 1644382085120

lst1=lst.reverse()
print(lst, type(lst))
# [17, 6, 12, 15, 20, 10] <class 'list'>
print(lst1)
# None

lst1=["Python", "Java", "HTML", "C"]
print(lst1,id(lst1))

# ['Python', 'Java', 'HTML', 'C'] 2368754827328
lst1.reverse()
print(lst1, id(lst1))
# ['C', 'HTML', 'Java', 'Python'] 2349529317440



