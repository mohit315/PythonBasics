greeting = 'Good Morning!'

if greeting == 'Good Morning!':
    print('Condition Matches')
else:
    print('Condition do Not Match')

print("if else condition is completed")


#for loops

obj = [2,3,5,7,9]

for i in obj:
    print(i*2)

# print sum of first 5 natural numbers i.e.  1+2+3+4+5 = 15
total = 0
#range(i,j) -> i to j-1
for j in range(1,6):
    total = total + j
print(total)
print ("*****************************************")

for k in range(1,10,2):
    print(k)
    print("******************Skipping First Index")
for m in range(10):
    print(m)

