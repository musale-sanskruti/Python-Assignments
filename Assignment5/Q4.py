ba = bytearray([65, 66, 67])
ba[0] = 97
print(ba)

#output : bytearray(b'aBC')
# reason-> bytearray is mutable, meaning you can modify its elements after creation.