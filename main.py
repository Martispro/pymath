from .matrix import *
from .function import *
from .utilities import *
from .utilities import *
from .variables import *

x = var("x")

a = matrix([[1, 2], [3, 4]])
b = identity(2)
c = matrix([[1, 2, 3]])
d = vector([1, 2, 3])

f = function("3*x+2", ["x"])
g = function("3*x*y + x + y", ["x", "y"])

print(f)
print("La función f en 5 vale: ", f(5))
print("La función g en 1 y 2 vale: ", g(1, 2))
print(evaluate(infix_postfix("3*2+1")))
print()

t = 3+2*x
print(t)
print(t.eval({"x": 3}))

print(a)
print()
print(b)
print()
print(a*b)
print()
print(d + c)