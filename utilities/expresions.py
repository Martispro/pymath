import string

__all__ = [
    "normalice",
    "simple_calc",
    "infix_postfix",
    "evaluate"
]

def normalice(function):
   normaliced_function = ""
   is_variable = False
   close_blacket = False

   for letter in function:
       if letter in string.ascii_letters and not is_variable:
           is_variable = True
       elif letter in string.ascii_letters and is_variable:
           normaliced_function += "*"
       elif (letter == "!" or letter == "(") and is_variable:
           normaliced_function += "*"
           is_variable = False
       else:
           is_variable = False

       if letter == ")" and not close_blacket:
           close_blacket = True
       elif close_blacket and (is_variable or letter == "(" or letter == "!"):
           normaliced_function += "*"
           close_blacket = False
       else:
           close_blacket = False

       normaliced_function += letter

   return normaliced_function

def simple_calc(num1, num2, simbol):
   match simbol:
       case "+":
           return num1 + num2
       case "-":
           return num1 - num2
       case "*":
           return num1 * num2
       case "/":
           return num1 / num2

#Corregir casos como a+b*!c+d para que se contemple el ! como un elemento de mayor prioridad que la multiplicación: corregido
#Cuando entra el + en el stack todos los elementos de mayor prioridad deben salir hasta solo lo de menor prioridad: corregido
def infix_postfix(funcion: str) -> str:
   operaciones = "+-*/()!"
   priority = {"+": (2, 1), "-": (2, 1), "*": (3, 1), "/": (3, 1), "(": (0, 1), "!": (4, 1)}
   postfix = ""
   operationStack = ""

   for simbol in funcion:
       if not simbol in operaciones:
           postfix += simbol
       else:
           if operationStack:
               if simbol == ")":
                   postfix += operationStack[:operationStack.find("(")]
                   operationStack = operationStack[operationStack.find("(")+1:]
                   continue
               elif simbol == "(":
                   operationStack = simbol + operationStack
                   continue
               elif priority[simbol][0] <= priority[operationStack[0]][0]:
                   while operationStack and priority[simbol][0] < priority[operationStack[0]][0]:
                       postfix += operationStack[0]
                       operationStack = operationStack[1:]

           operationStack = simbol + operationStack

   postfix += operationStack

   return postfix

def evaluate(function: str) -> int:
   operaciones = "+-*/()"
   postfixFunction = infix_postfix(function)
   resul = ""

   for simbol in postfixFunction:
       if not simbol in operaciones:
           resul += simbol
       else:
           a = resul[len(resul)-1]
           resul = resul[:-1]

           b = resul[len(resul)-1]
           resul = resul[:-1]

           resul += str(simple_calc(int(b), int(a), simbol))

   return int(resul)