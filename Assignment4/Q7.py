d = {1: "One", 1: "ONE", 2: "TWO"}
print(d)

#output :  {1: "ONE", 2: "TWO"}
# The reason for the above output is, 
# that dictionary keys must be unique, therefore
# python processes, 1:"One" - created a key value pair
# 1:"ONE" - the key 1 already exists, so its value gets updated from "One" to "ONE"
# 2: "TWO" – Adds a new key-value pair.

