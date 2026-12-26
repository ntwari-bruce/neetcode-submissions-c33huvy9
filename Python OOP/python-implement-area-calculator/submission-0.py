import math

class AreaCalc:
    # TODO: Implement calculate method
    def calculate(self, *args):
        if len(args) == 1:
            pi = math.pi
            return round(pi * (args[0] ** 2), 2)
        elif len(args) == 2:
            args1, args2 = args
            return args1 * args2
    
# Don't modify the following code
calc = AreaCalc()
print(calc.calculate(5))    
print(calc.calculate(4, 6))
