str = 'qademo.com'
str1= 'qa'
str2='demo.com'

print(str[1])
#In Python it consider range as 0 to n-1 for string range i,e 0 to 5 we write as o:6
print(str[0:6])

#concatenation
print(str1+str2)

#Substring exist or not check/validation
print(str2 in str)

var = str.split(".")
print(var)
print(var[0])

str3 = 'great '
#for removing white/blank space
print(str3.strip())
str4 = ' testing '
#for removing left space
print(str4.lstrip())
#for removing right space
print(str4.rstrip())