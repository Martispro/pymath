import string

__all__ = [
    "operaciones",
    "normalice",
    "simple_calc",
    "infix_postfix",
    "evaluate"
]

operaciones = ["+", "-", "*", "/", "(", ")"]

def str_list(function: str) -> list:
    resul = []
    element = ""
    for simbol in function:
        if simbol in operaciones:
            resul.append(element)
            resul.append(simbol)
            element = ""
        else:
            element += simbol

    if element:
        resul.append(element)

    return resul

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
def infix_postfix(strfuncion: str) -> list:
   funcion = str_list(strfuncion)
   priority = {"+": (2, 1), "-": (2, 1), "*": (3, 1), "/": (3, 1), "(": (0, 1)}
   postfix = []
   operationStack = []

   for simbol in funcion:
       if not simbol in operaciones:
           postfix.append(simbol)
       else:
           if operationStack:
               if simbol == ")":
                   postfix.append(operationStack[:operationStack.find("(")])
                   operationStack = operationStack[operationStack.find("(")+1:]
                   continue
               elif simbol == "(":
                   operationStack.insert(0, simbol)
                   continue
               elif priority[simbol][0] <= priority[operationStack[0]][0]:
                   while operationStack and priority[simbol][0] < priority[operationStack[0]][0]:
                       postfix.append(operationStack[0])
                       operationStack = operationStack[1:]

           operationStack.insert(0, simbol)

   postfix.extend(operationStack)

   return postfix

# Pre: The function must be in postfix notation
def evaluate(funcion: list) -> int:
   resul = []

   for simbol in funcion:
       if not simbol in operaciones:
           resul.append(simbol)
       else:
           a = resul[len(resul)-1]
           resul.pop()

           b = resul[len(resul)-1]
           resul.pop()

           resul.append(str(simple_calc(int(b), int(a), simbol)))

   return int(resul[0])