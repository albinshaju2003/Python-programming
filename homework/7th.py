class Calculator:
    def add(self, x, y): return x + y
    def subtract(self, x, y): return x - y
    def multiply(self, x, y): return x * y
    def divide(self, x, y): return x / y
cal = Calculator()
print(cal.add(5, 3), cal.subtract(5, 3), cal.multiply(5, 3), cal.divide(5, 3))
