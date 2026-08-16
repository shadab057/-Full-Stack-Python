# ----------- solve the following problem by using sets with set functions\

cp={"Virat Kohli", "Rohit Sharma", "MS Dhoni", "Ross Taylor"}
tp={"Roger Federer", "Rafael Nadal", "Novak Djokovic","Ross Taylor"}
print(cp, type(cp)) # {'Ross Taylor', 'MS Dhoni', 'Rohit Sharma', 'Virat Kohli'} <class 'set'>
print(tp, type(tp)) # {'Ross Taylor', 'Novak Djokovic', 'Roger Federer', 'Rafael Nadal'} <class 'set'>
# Find the name of all the players who are playing all types of Games
allcptp=cp.union(tp)
print(allcptp, type(allcptp)) # {'Rohit Sharma', 'Roger Federer', 'Novak Djokovic', 'Rafael Nadal', 'MS Dhoni', 'Ross Taylor', 'Virat Kohli'} <class 'set'>

# Find the names of the players who are playing both cricket and tennis 
bothcptp=cp.intersection(tp)
print(bothcptp, type(bothcptp)) # {'Ross Taylor'} <class 'set'>

# Find the names of the players who are playing only cricket but not tennis
onlycp=cp.difference(tp)
print(onlycp, type(onlycp)) 
# {'MS Dhoni', 'Rohit Sharma', 'Virat Kohli'} <class 'set'>)
 

# Find the names of the players who are playing only tennis but not cricket
onlytp=tp.difference(cp)
print(onlytp, type(onlytp)) 
# {'Novak Djokovic', 'Roger Federer', 'Rafael Nadal'} <class 'set'>

# find the names of the players who are exclusively playing cricket and tennis
exclcptp=cp.symmetric_difference(tp)
print(exclcptp, type(exclcptp))


# ------  solve the following problem by using sets without using set functions 
# Consider the following  
C_P = {"Rohit", "Kohli", "Rossum"}  
T_P = {"Travis", "Kinney", "Rossum"}  
# a) Find the names of all the players who are playing all types of Games -- union() OR Bitwise OR (|) operator 
allcptp = C_P.union(T_P)
print(allcptp, type(allcptp))
# {'Kinney', 'Kohli', 'Rossum', 'Rohit', 'Travis'} <class 'set'>
allcptp=C_P | T_P   # OR 
print(allcptp, type(allcptp))
# {'Kinney', 'Rohit', 'Travis', 'Kohli', 'Rossum'} <class 'set'>

# b) Find the names of the players who are playing Both Cricket and Tennis  -- intersection() OR Bitwise AND (&) operator

bothcptp = C_P.intersection(T_P)
print(bothcptp, type(bothcptp))
# {'Rossum'} <class 'set'>
bothcptp=C_P & T_P  # AND operator
print(bothcptp, type(bothcptp))
# {'Rossum'} <class 'set'>

# c) Find the names of the players who are playing Only Cricket But not Tennis  -- difference() OR Arithmetic operator (-)
onlycp = C_P.difference(T_P)
print(onlycp, type(onlycp)) 
# {'Kohli', 'Rohit'} <class 'set'>
onlycp=C_P - T_P  # difference operator
print(onlycp, type(onlycp))
# {'Kohli', 'Rohit'} <class 'set'>  

# d) Find the names of the players who are playing Only Tennis But not Cricket  -- difference() OR Arithmetic operator (-)  
onlytp = T_P.difference(C_P)
print(onlytp, type(onlytp))     
# {'Kinney', 'Travis'} <class 'set'>
onlytp=T_P - C_P  # difference operator
print(onlytp, type(onlytp)) 
# {'Kinney', 'Travis'} <class 'set'>

# e) Find the names of the players who are Exclusively playing Cricket and Tennis -- symmetric_difference() OR Bitwise XOR (^) operator
exclcptp = C_P.symmetric_difference(T_P)
print(exclcptp, type(exclcptp)) 
# {'Kinney', 'Rohit', 'Travis', 'Kohli'} <class 'set'>
exclcptp=C_P ^ T_P  # XOR operator
print(exclcptp, type(exclcptp)) 
# {'Travis', 'Rohit', 'Kohli', 'Kinney'} <class 'set'>
