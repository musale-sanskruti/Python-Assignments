a = 10
b = 10

print(id(a))  
print(id(b))
#output: 
#140720327005384
#140720327005384

#reason : Here both the variables are stored at same memory address as python reuses immutable objects like "int" in above case.

a = [10]
b = [10]

print(id(a))
print(id(b))
#output
#2305818124480
#2305818272704

#reason :
#Here lists are mutable therefore each variable is assigned a seperate memory
