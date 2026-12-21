
s = "Python"
print(id(s))

s = s + "3"
print(id(s))

# The ID changes because string concatenation created a new string
# object rather than modifying the existing one