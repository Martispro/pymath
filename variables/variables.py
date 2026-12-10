from .temp_obj import *
from ..utilities import simple_calc

__all__ = [
    "var",
]

def var_accepted(object):
    return isinstance(object, int) or isinstance(object, float)

def temp_accepted(object):
    return isinstance(object, int) or isinstance(object, float) or isinstance(object, Expresion)

class var:
    def __init__(self, name: str):
        self.name = name

    def __add__(self, other):
        if var_accepted(other):
            return Expresion("+", self, other)
        else:
            return NotImplemented

    def __radd__(self, other):
        if var_accepted(other):
            return Expresion("+", other, self)
        else:
            return NotImplemented

    def __sub__(self, other):
        if var_accepted(other):
            return Expresion("-", self, other)
        else:
            return NotImplemented

    def __rsub__(self, other):
        if var_accepted(other):
            return Expresion("-", other, self)
        else:
            return NotImplemented

    def __mul__(self, other):
        if var_accepted(other):
            return Expresion("*", self, other)
        else:
            return NotImplemented

    def __rmul__(self, other):
        if var_accepted(other):
            return Expresion("*", other, self)
        else:
            return NotImplemented
        
    def __truediv__(self, other):
        if var_accepted(other):
            return Expresion("/", self, other)
        else:
            return NotImplemented

    def __rtruediv__(self, other):
        if var_accepted(other):
            return Expresion("/", other, self)
        else:
            return NotImplemented

    def __pow__(self, other):
        if var_accepted(other):
            return Expresion("**", self, other)
        else:
            return NotImplemented

    def __rpow__(self, other):
        if var_accepted(other):
            return Expresion("**", other, self)
        else:
            return NotImplemented

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Variable({self.name})"

#Expresion object that saves the expresion created by a vaiable and can evalueate it
class Expresion:
    def __init__(self, operation, element1, element2):
        self.operation = operation
        self.a = element1
        self.b = element2

    def eval(self, values: dict):
        a, b = self.a, self.b

        if isinstance(self.a, Expresion):
            a = self.a.eval(values=values)

        if isinstance(self.b, Expresion):
            b = self.b.eval(values=values)

        if isinstance(self.a, var):
            if self.a.name in values.keys():
                a = values[self.a.name]

        if isinstance(self.b, var):
            if self.b.name in values.keys():
                b = values[self.b.name]

        return simple_calc(a, b, self.operation)
    
    def __add__(self, other):
        if temp_accepted(other):
            return Expresion("+", self, other)
        else:
            return NotImplemented

    def __radd__(self, other):
        if temp_accepted(other):
            return Expresion("+", other, self)
        else:
            return NotImplemented

    def __sub__(self, other):
        if temp_accepted(other):
            return Expresion("-", self, other)
        else:
            return NotImplemented

    def __rsub__(self, other):
        if temp_accepted(other):
            return Expresion("-", other, self)
        else:
            return NotImplemented

    def __mul__(self, other):
        if temp_accepted(other):
            return Expresion("*", self, other)
        else:
            return NotImplemented

    def __rmul__(self, other):
        if temp_accepted(other):
            return Expresion("*", other, self)
        else:
            return NotImplemented

    def __truediv__(self, other):
        if temp_accepted(other):
                    return Expresion("/", self, other)
        else:
            return NotImplemented

    def __rtruediv__(self, other):
        if temp_accepted(other):
            return Expresion("/", other, self)
        else:
            return NotImplemented

    def __pow__(self, other):
        if temp_accepted(other):
            return Expresion("**", self, other)
        else:
            return NotImplemented

    def __rpow__(self, other):
        if temp_accepted(other):
            return Expresion("**", other, self)
        else:
            return NotImplemented

    def __str__(self):
        if self.operation in ["*", "/", "**"]:
            return f"{self.a}{self.operation}{self.b}"
        return f"{self.a} {self.operation} {self.b}"

    def __repr__(self):
        return f"Expreison({self.operation}({self.a}, {self.b}))"