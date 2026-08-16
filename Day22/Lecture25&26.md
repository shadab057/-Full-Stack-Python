**Set Category Data Types**

Index
) Properties of set
) What is tuple 
) Notations of tuple
) Types of tuple
) Operations of tuple 
) Pre-defined function in tuple
) Nested OR inner tuple 
) Combination tuples with list
) programming Example

Maths --- Set Theory --> Set is collection of objects ❌
- Collection of well-Defined Elements / Objects / values--same type or Different type Both the Types 

Consider the following

A = {10, 20, 30}
B = {15, 20, 25}    **Find A ∪ B**

A ∪ B = {10, 20, 30} ∪ {15, 20, 25}
C = A ∪ B = {10, 20, 30, 15,25}

OR

D = {15, 20, 25, 10, 30} ---- Correct

OR

E = {10, 15, 20, 25, 30} ---- Correct

OR

F = {30, 25, 20, 15, 10} ---- Correct

- The purpose of Set Category Data type is that " to store Multiple values either of same type or Different type OR both the types in single object with Unique elements only [Duplicates are not allowed].
) We have 2 Data types in Set category. They are

1. Set (Mutable and Immutable)
2. frozenset (Immutable)


-----  Set -------

Index
----------------
-    Properties of set
-    What is set
-    Notations of set
-    Types of sets
-    Operations on sets
-    Pre-defined Functions in sets
-    Nested OR Inner sets
-    Combination set with tuples with list
-    Programming Examples

-------------

- Set is one of the Pre-Defined class and treated as Set Data type.
- The purpose of set data type is that " to store Multiple values either of same type or Different type OR both the types in single object with Unique elements only [Duplicates are not allowed].
- The values of set must stored within curly Braces {} and Values must be separated by comma.
- Syntax: setobj={val1, val2,....,val-n}
- We have two Data types in set category. They are
     1. Set(Mutable and Immutable)
     2. Frozenset (Immutable)
- Set Object never maintains Insertion order bcoz PVM Display any of the Possibility of the elements of set
- On the Object of set, we can't perform Indexing and Slicing Operations bcoz set never maintains Insertion order.
- An object of set belongs to Both Mutable bcoz doing changes at Same address and Immutable bcoz it never allows us to perform item assegnment
- In python prgramming, we can create two types of set objects. they are 
   a) Empty Set
   b) Non-Empty Set

Empty Set
- An Empty-Set is one which does not contains any Elements and whose length is 0
- Syntax: setobj=set()

Non-Empty-Set
- A Non-Empty-set is one which contians elements and whose length is > 0
- syntax: setobj=(val1,val2,....val-n)



> Pre- defined function in sets --------------
- we know tha on the object od set, we can't perform indexing and slicing operations bcoz set never maintains insertion order.
- but on set objects we can perform different operation by using pre-defined functions which are present in set object. they are:



>  add()
- syntax: setobj.add(value)
- This funciton is used adding the value to set object.
- 

### Lecture - 26 ###

> remove()
- syntax: setobj.remove(value)
- This function is used for removing the value from set object
- if the value does not exist in set object and if try to remove then we get 

> discard()
- Syntax: setobj.discard(value)
- This function is used for removing the value from set object
- if the value does not exist in set object and if try to discard then we never get KeyError
-  

> pop()
- syntax: setobj.pop(index)
-  This function is used for removing any arbitrary element from set object provided NO ORDER OF DISPLAY
-  This function is used for removing always FIRST ELEMENT from set object provided NO ORDER OF DISPLAY is shown 

> clear()
- syntax: setobj.clear()
- This function is used for removing all the elements from non=empty set object.
- if we call this function emptty set object we get keyerror. 



> isdisjoint()
- This function returns True provided There is no common element present in setobj1 and setobj2(called Disjoint)
- This function returns False provided There is atleast one common element present in setobj1 and setobj2(called Non-Disjoint Sets)
- Syntax: setobj1.isdisjoint(setobj2)

> issuperset()
- Syntax: setobj1.issuperset(setobj2)
- This function returns True provided setobj1 contains all the elements of setobj2 otherwise it return False.

> issubset()
- Syntax: setobj1.issubset(setobj2)
-  This function returns True provided all the Elements of setobj1 are present in setobj are present in setobj2. otherwise it returns False.



----------- DAY-23   LEC - 27 -----------------

- union()
- inersection()

- difference()
- symmetric_difference()
- symmetric_difference_update()
- update()


