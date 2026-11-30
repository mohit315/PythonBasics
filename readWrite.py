#Open the file
file = open('test.txt')
#read all content of the file
print(file.read())
#read n number of characters by passing parameter
print(file.readline())
print(file.readline(3))
file.close()