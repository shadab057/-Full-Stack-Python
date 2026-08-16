> union()
- This function is used for obtaining unique value of setobj1 and setobj2 and place them in setobj3.
- setobj3=setobj1.union(setobj2)



> inersection()
- setobj3=setobj1.intersection(setobj2)
- This function is used for obtaining common elements from both setobj1 and setobj2
- 

> difference()
- The difference() method returns elements that are in the first set but NOT in the second set
- syntax: setobj3=setobj1.difference(setobj2)
- This fucntion removes the common elements from both setobj1 and setobj2 and takes remaining elements from setobj1 and place them in setobj3.

> symmetric_difference()
- In Maths, we call this operation as Delta
- Syntax: setobj1.symmetric_difference(setobj2)
- This fucntion removes the common elements from both setobj1 and setobj2 and takes remaining elements from setobj1 and setobj2 place them in setobj3
- setobj3=setobj1.union(setobj2).difference(setobj1.intersection(setobj2))

> symmetric_difference_update()
- Syntax: setobj1.symmetric_difference_update(setobj2)
- This Function Removes the Common Elements from Both setobj1 and setobj2 and takes remaining elements from setobj1 and setobj2 and place them in setobj1 itself.
- There is no indexing and slicing.
- 

> update()
- little older function union function 
- setobj1.update(setobj2)
- This Function is used for Adding OR Merging of setobj2 Elements with setobj1
- 
