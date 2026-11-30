# There are different types of data types in Python. Some built-in Python data types are:

# Numeric data types: int, float, complex
# String data types: str
# Sequence types: list, tuple, range
# Binary types: bytes, bytearray, memoryview
# Mapping data type: dict
# Boolean type: bool
# Set data types: set, frozenset

#list []
values = [1, 2, 'Mohit', 4, 5]

print(values[3])
print(values[0])
print(values[1])
print(values[2])

# Operation: How to add/insert value into the list
values.insert(3, 'Adhiya')
print(values)
values.append('End')
print(values)

# to replace existing values
values[2] = 'MOHIT'
print(values)
# to delete values
del values[0]
print(values)

# Tuples() : It is immutable cannot be edited
val  = (1 ,2 , 'Mohit',4.5)
print(val)

# val[2] = 'MOHIT'

# Dictionary {key:value}
dic = {'a': 2, 'b': 3, 'c': 4, 4: 'Hello World', 'd':'test'}
print(dic[4])
print(dic['a'])
print(dic['b'])
print(dic['c'])

