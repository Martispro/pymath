from ..utilities import *
from ._utilities import _substitute
from ..variables.variables import Expresion, var

__all__ = [
    "function"
]
def expfunc_op(object):
    return isinstance(object, function) or isinstance(object, int) or isinstance(object, float) or isinstance(object, var) or isinstance(object, Expresion)

class Function:
    def __repr__(self):
        return f"function({self.expresion} with respect to {self.variables})"

class strfunction(Function):
    def __init__(self, expresion: str, variables: list):
        self.expresion = normalice(expresion.replace(" ", ""))
        try:
            self.postfix = infix_postfix(self.expresion)
        except Exception as e:
            print(f"An {e} exception has ocurred while evaluating the expresion")
        
        self.variables = variables

    def eval(self, values: dict):
        if len(values) < len(self.variables):
            return function(_substitute(expresion=self.expresion, values=values), [i for i in self.variables if not i in values.keys()])
        elif len(values) > len(self.variables):
            raise ValueError("There are more values than variables in the function.")

        return evaluate(_substitute(expresion=self.postfix, values=values))

    def __call__(self, *values):
        if len(values) > len(self.variables):
            raise ValueError("the number of parameters is incorrect.")

        substitutions = {key: value for key, value in zip(self.variables, values)}

        return self.eval(substitutions)
    
    def __add__(self, other):
        return operate_strfunc(self, other, "+")

    def __radd__(self, other):
        return operate_strfunc(self, other, "+", True)

    def __sub__(self, other):
        return operate_strfunc(self, other, "-")

    def __rsub__(self, other):
        return operate_strfunc(self, other, "-", True)

    def __mul__(self, other):
        return operate_strfunc(self, other, "*")

    def __rmul__(self, other):
        return operate_strfunc(self, other, "*", True)

    def __truediv__(self, other):
        return operate_strfunc(self, other, "/")

    def __rtruediv__(self, other):
        return operate_strfunc(self, other, "/", True)
    
    def __pow__(self, other):
        return operate_strfunc(self, other, "**")

    def __rpow__(self, other):
        return operate_strfunc(self, other, "**", True)

    def __str__(self):
        return f"{", ".join(self.variables)} -> {self.expresion}"

class exfunction(Function):
    def __init__(self, expresion: Expresion, variables: list):
        self.expresion = expresion
        self.variables = variables

    def eval(self, values: dict):
        if len(values) > len(self.variables):
            raise ValueError("There are more values than variables in the function.")

        return self.expresion.eval(values)

    def __call__(self, *values):
        if len(values) > len(self.variables):
            raise ValueError("the number of parameters is incorrect.")

        substitutions = {key.name: value for key, value in zip(self.variables, values)}

        return self.eval(substitutions)

    def __add__(self, other):
        return operate_expfunc(self, other, "+")

    def __radd__(self, other):
        return operate_expfunc(self, other, "+", True)

    def __sub__(self, other):
        return operate_expfunc(self, other, "-")

    def __rsub__(self, other):
        return operate_expfunc(self, other, "-", True)

    def __mul__(self, other):
        return operate_expfunc(self, other, "*")

    def __rmul__(self, other):
        return operate_expfunc(self, other, "*", True)

    def __truediv__(self, other):
        return operate_expfunc(self, other, "/")

    def __rtruediv__(self, other):
        return operate_expfunc(self, other, "/", True)

    def __pow__(self, other):
        return operate_expfunc(self, other, "**")

    def __rpow__(self, other):
        return operate_expfunc(self, other, "**", True)

    def __str__(self):
        return f"{", ".join(map(lambda x: x.name, self.variables))} -> {self.expresion}"

def uni_list(a, b):
    resul = list(a)
    for i in b:
        if not i in resul:
            resul.append(i)

    return resul

def operate_expfunc(a, b, operation, r=False):    
    if isinstance(b, int) or isinstance(b, float):
        if r:
            return exfunction(Expresion(operation, b, a.expresion, a.variables), a.variables)
        return exfunction(Expresion(operation, a.expresion, b, a.variables), a.variables)
    elif isinstance(b, var):
        variables = list(a.variables)
        if not b.name in variables:
            variables.append(b)
        if r:
            return exfunction(Expresion(operation, b, a.expresion, variables), variables)
        return exfunction(Expresion(operation, a.expresion, b, variables), variables)
    elif isinstance(b,Expresion):
        variables = uni_list(a.variables, b.variables)
        if r:
            return exfunction(Expresion(operation, b, a.expresion, variables), variables)
        return exfunction(Expresion(operation, a.expresion, b, variables), variables)
    elif isinstance(b, Function):
        variables = uni_list(a.variables, b.variables)
        if r:
            return exfunction(Expresion(operation, b.expresion, a.expresion, variables), variables)
        return exfunction(Expresion(operation, a.expresion, b.expresion, variables), variables)
    else:
        return NotImplemented

def operate_strfunc(a, b, operation, r=False):
    if isinstance(b, int) or isinstance(b, float):
        if r:
            return exfunction(f"{b}{operation}{a.expresion}", a.variables)
        return exfunction(f"{a.expresion}{operation}{b}", a.variables)
    elif isinstance(b, var):
        variables = a.variables
        if not b.name in variables:
            variables.extend(b.name)
        if r:
            return exfunction(f"{b}{operation}{a.expresion}", variables)
        return exfunction(f"{a.expresion}{operation}{b}", variables)
    elif isinstance(b, Expresion):
        if r:
            return exfunction(f"{b}{operation}{a.expresion}", uni_list(a.variables, b.variables))
        return exfunction(f"{a.expresion}{operation}{b}", uni_list(a.variables, b.variables))
    elif isinstance(b, Function):
        if r:
            return exfunction(f"{b.expresion}{operation}{a.expresion}", uni_list(a.variables, b.variables))
        return exfunction(f"{a.expresion}{operation}{b.expresion}", uni_list(a.variables, b.variables))
    else:
        return NotImplemented

def function(expresion, *variables):
    if len(variables) < 1:
        raise ValueError("There should be at leats 1 variable")

    if isinstance(expresion, str) and isinstance(variables[0], str):
        return strfunction(expresion=expresion, variables=variables)
    elif isinstance(expresion, Expresion) and isinstance(variables[0], var):
        return exfunction(expresion=expresion, variables=variables)
    else:
        raise ValueError("The format of the parameters of the functions is incorrect.")