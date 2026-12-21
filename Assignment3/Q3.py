def fun():
    x = 10
    print(x)

fun()
print(x)

#output: 10
#        line 6: NameError: name 'x' is not defined

# The reason for above output is as such because variable 'x' is defined locally inside function fun()
# and therefore its value that is 10 is printed but since it is locally defined it is not accessible 
#outside the function fun() and is not printed at line 6.
         