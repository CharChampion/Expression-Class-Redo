class Expression:

    def __init__(self, num1, num2, num3):
        self.num1 = num1
        self.num2 = num2
        self.num3 = num3
    
    def display(self):
        print(f"The sum of all your inputted numbers are {self.num1 + self.num2 + self.num3}.")

a = int(input("Enter the first integer: "))
b = int(input("Enter the second integer: "))
c = int(input("Enter the third integer: "))

obj = Expression(a, b, c)
obj.display()