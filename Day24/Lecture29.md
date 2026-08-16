
- Neither indexcing and slicing is not possible 


> Frozenset
- elimating a duplicate number or string 
- convert into unique type 
- 'frozenset' is one of the pre-defined classes and treated as a set data type.
- Purpose: To store multiple values (similar type, different type, or both) in a single object with unique values.
- Elements of a frozenset must be obtained from other objects like set, tuple, or list.
     - Syntax: frozensetobj = frozenset(set/list/tuple)
- A frozenset object never maintains insertion order because the Python Virtual Machine (PVM) can display any possible arrangement of elements.
- Indexing and slicing operations are not supported since insertion order is not maintained.
- A frozenset is immutable:
    No item assignment
    Cannot modify, change, or add elements
- Types of frozenset objects:
    a) Empty frozenset
    b) Non-empty frozenset

- a) Empty frozenset
An empty frozenset does not contain any elements and its length is 0
  Syntax: frozensetobj = frozenset()

- b) Non-Empty frozenset
A non-empty frozenset contains elements and its length is greater than 0.
   Syntax: frozensetobj = frozenset({val1, val2, .... val-n})
frozensetobj = frozenset((val1, val2, .... val-n))
frozensetobj = frozenset([val1, val2, .... val-n])

>  NOTE:

- The functionality of frozenset is similar to set.
- A set object is mutable (supports add, remove, pop, discard, etc.) but does not allow item assignment.
- A frozenset object is immutable:
     • Cannot perform add, remove, pop, discard, etc.
     • Cannot perform item assignment.

> Functions in frozenset
- `isdisjoint()` :Checks whether two sets have no common elements
- `issuperset()` : Checks whether a set contains another set
- `issubset()` :  Checks whether a set is contained in another set 
- `union()` : Combines elements from both sets
- `intersection()`: Returns common elements
- `difference()` : Returns elements present only in the first set
- `symmetric_difference()` : Returns elements present in either set, but not both
-`copy()`: Creates a copy of the frozenset

> Functions not Present in frozenset - immutable
- add()
- remove()
- discard()
- clear()
- pop()
- update()
- symmetric_difference_update()


- fs1=frozenset({10,20,30,409})
print(fs1,type(fs1),id(fs1))------frozenset({409, 10, 20, 30}) <class 'frozenset'> 2068835340960
- fs2=fs1.copy() # Deep Copy
print(fs2,type(fs2),id(fs2))----frozenset({409, 10, 20, 30}) <class 'frozenset'> 2068835340960

=>In General, Immutable Object content is Not Possible to copy\ In here. Where as in the case of tuple, we are able to copy its content to another frozenset object. Here Original frozenset object and copied frozenset object contains Same Memory Address and Not at all possible to Modify / Change their content.