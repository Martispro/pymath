from ..utilities import *
from ._utilities import _substitute
from ..variables.variables import Expresion, var

__all__ = [
    "function"
]

class strfunction:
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
        if len(values) != len(self.variables):
            raise ValueError("the number of parameters is incorrect.")

        substitutions = {key: value for key, value in zip(self.variables, values)}

        return self.eval(substitutions)

    def __str__(self):
        return f"{", ".join(self.variables)} -> {self.expresion}"

    def __repr__(self):
        return f"function({self.expresion} with respect to {self.variables})"

class exfunction:
    def __init__(self, expresion: Expresion, variables: list):
        self.expresion = expresion
        self.variables = [i.name for i in variables]

    def eval(self, values: dict):
        if len(values) < len(self.variables):
            #solucionar en caso que se trate de un tipo Expresion
            return function(_substitute(expresion=self.expresion, values=values), [i for i in self.variables if not i in values.keys()])
        elif len(values) > len(self.variables):
            raise ValueError("There are more values than variables in the function.")

        return self.expresion.eval(values)

    def __call__(self, *values):
        if len(values) != len(self.variables):
            raise ValueError("the number of parameters is incorrect.")

        substitutions = {key: value for key, value in zip(self.variables, values)}

        return self.eval(substitutions)

    def __str__(self):
        return f"{", ".join(self.variables)} -> {self.expresion}"

    def __repr__(self):
        return f"function({self.expresion} with respect to {self.variables})"

def function(expresion, *variables):
    if len(variables) < 1:
        raise ValueError("There should be at leats 1 variable")

    if isinstance(expresion, str) and isinstance(variables[0], str):
        return strfunction(expresion=expresion, variables=variables)
    elif isinstance(expresion, Expresion) and isinstance(variables[0], var):
        return exfunction(expresion=expresion, variables=variables)
    else:
        raise ValueError("The format of the parameters of the functions is incorrect.")