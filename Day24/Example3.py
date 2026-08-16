fs1=frozenset({10, 20, 30, 40})
fs2=frozenset({10, 20, 35, 45})
fs3=frozenset({1, 2, 3, 4})
print(fs1.isdisjoint(fs3))
# True

print(fs1.isdisjoint(fs2))
# False

print(fs1.issuperset({10, 20}))
# True

# print(fs1.issuperset({10, 20, 25}))
# # False

print(fs1.issuperset({10, 20, 30, 40, 50, 60, 70, 80}))
# True

# print(fs1.issuperset({12, 20, 30, 40, 50 ,60 , 70, 80}))
# # False


print(fs1.union(fs2))
# frozenset({35, 40, 10, 45, 20, 30})

print(fs1.intersection(fs2))
# frozenset({10, 20})

print(fs2.difference(fs1))
# frozenset({35, 45})

print(fs1.symmetric_difference(fs2))
# frozenset({35, 40, 45, 30})


# - add() - frozenset' object has no attribute 'add'
# - remove() - frozenset' object has no attribute 'remove'
# - discard() - frozenset' object has no attribute 'discard'
# - clear() - frozenset' object has no attribute 'clear'
# - pop() - frozenset' object has no attribute 'pop'
# - update() - frozenset' object has no attribute 'update'
# - symmetric_difference_update() - frozenset' object has no attribute 'symmetric_difference_update'
