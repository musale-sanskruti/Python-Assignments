b = bytes([65, 66, 67])
print(b)

#output : b'ABC'

#How does it work internally?
# bytes() converts each integer into an 8-bit byte.
# Each number corresponds to an ASCII character.
# Python displays printable ASCII values as characters.