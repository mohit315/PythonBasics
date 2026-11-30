class BasicCalculator:

    def __init__(self, a=10, b=5):

        self.a = a

        self.b = b



    def addition(self):

        return self.a + self.b



    def subtraction(self):

        return self.a - self.b



    def multiplication(self):

        return self.a * self.b



    def division(self):

        if self.b == 0:

            raise ZeroDivisionError("Cannot divide by zero")

        return self.a / self.b





if __name__ == "__main__":

    calc = BasicCalculator()

    print(f"1. Addition: {calc.a} + {calc.b} = {calc.addition()}")

    print(f"2. Subtraction: {calc.a} - {calc.b} = {calc.subtraction()}")

    print(f"3. Multiplication: {calc.a} * {calc.b} = {calc.multiplication()}")

    print(f"4. Division: {calc.a} / {calc.b} = {calc.division()}")

