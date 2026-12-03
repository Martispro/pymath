from ..utilities import *
from ._utilities import _substitute

class function:
    def __init__(self, expresion: str, variables: list[str] = ["x"]):
        self.expresion = normalice(expresion.replace(" ", ""))
        self.variables = variables
        try:
            self.postfix = infix_postfix(self.expresion)
        except Exception as e:
            print(f"An {e} exception has ocurred while evaluating the expresion")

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