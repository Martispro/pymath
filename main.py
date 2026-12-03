from .matrix import *
from .function import *
from .utilities import *

a = matrix([[1, 2], [3, 4]])
b = identity(2)
c = matrix([[1, 2, 3]])
d = vector([1, 2, 3])

f = function("3*x+2", ["x"])

print(f.expresion)
print(f.postfix)
print(f(2))
print(evaluate(infix_postfix("3*2+1")))
print()
print(a)
print()
print(b)
print()
print(a*b)
print()
print(d + c)