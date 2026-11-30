class Calc:
    #class variables
    num = 100

    # default constructor
    def __init__(self,a,b):
        print("I am called automatically when object is created")
        self.firstNumber = a
        self.secondNumber = b

    def getData(self):
        print("I am now executing as method in class")

    def Summation(self):
        return self.firstNumber + self.secondNumber + Calc.num

#Syntax to create object in python
obj = Calc(2,3)
obj.getData()
print(obj.Summation())

obj1 = Calc(4,5)
obj1.getData()
print(obj1.Summation())