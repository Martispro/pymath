from .temp_obj import *
from ..utilities import simple_calc

#Usar objetos temporales del tipo 3*x+2 -> +(*(3, x), 2) siedno *(x, 3) un objeto temporal
#intermedio facil de evaluar y que se crea siguiendo la gerarquia de operaciones que 
#python aplica al evaluar

__all__ = [
    "var",
]

def var_accepted(object):
    return isinstance(object, int) or isinstance(object, float)

def temp_accepted(object):
    return isinstance(object, int) or isinstance(object, float) or isinstance(object, temp)

class var:
    def __init__(self, name: str):
        self.name = name

    def __add__(self, other):
        if var_accepted(other):
            return temp("+", self, other)
        else:
            raise ValueError(f"Error while adding a {type(other)} wih the avriable {self.name}")

    def __radd__(self, other):
        return self.__add__(other=other)

    def __sub__(self, other):
        if var_accepted(other):
            return temp("-", self, other)
        else:
            raise ValueError(f"Error while substracting a {type(other)} wih the avriable {self.name}")

    def __rsub__(self, other):
        return self.__sub__(other=other)

    def __mul__(self, other):
        if var_accepted(other):
            return temp("*", self, other)
        else:
            raise ValueError(f"Error while multipliing a {type(other)} wih the avriable {self.name}")

    def __rmul__(self, other):
        return self.__mul__(other=other)

    def __truediv__(self, other):
        if var_accepted(other):
            return temp("/", self, other)
        else:
            raise ValueError(f"Error while dividing a {type(other)} wih the avriable {self.name}")

    def __rtruediv__(self, other):
        return self.__truediv__(other=other)

    def __pow__(self, other):
        if var_accepted(other):
            return temp("**", self, other)
        else:
            raise ValueError(f"Error while elevating a {type(other)} wih the avriable {self.name}")

class temp:
    def __init__(self, operation, element1, element2):
        self.operation = operation
        self.a = element1
        self.b = element2

    def eval(self, values: dict):
        a, b = self.a, self.b

        if isinstance(self.a, temp):
            a = self.a.eval(values=values)

        if isinstance(self.b, temp):
            b = self.b.eval(values=values)

        if isinstance(self.a, var):
            a = values[self.a.name]

        if isinstance(self.b, var):
            b = values[self.a.name]

        return simple_calc(a, b, self.operation)
    
    def __add__(self, other):
        if temp_accepted(other):
            return temp("+", self, other)
        else:
            raise ValueError(f"Error while adding a {type(other)} with a temp object")

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        if temp_accepted(other):
            return temp("-", self, other)
        else:
            raise ValueError(f"Error while substracting a {type(other)} with a temp object")

    def __rsub__(self, other):
        return self.__sub__(other)

    def __mul__(self, other):
        if temp_accepted(other):
            return temp("*", self, other)
        else:
            raise ValueError(f"Error while mult a {type(other)} with a temp object")

    def __rmul__(self, other):
        return self.__mul__(other)

    def __truediv__(self, other):
        if temp_accepted(other):
                    return temp("/", self, other)
        else:
            raise ValueError(f"Error while dividing a {type(other)} with a temp object")

    def __rtruediv__(self, other):
        return self.__truediv__(other)