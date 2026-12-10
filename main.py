from .matrix import *
from .function import *
from .utilities import *
from .utilities import *
from .variables import *

x = var("x")
y = var("y")
z = var("z")

a = matrix([[1, 2], [3, 4]])
b = identity(2)
c = matrix([[1, 2, 3]])
d = vector([1, 2, 3])

f = function("3*x+2", "x")
g = function("3*x*y + x + y", "x", "y")
h = function(3*x + 3, x)
s = function(3*x + 3*y, y, x)

l = s + 3*z

print(f)
print(h)
print(l)
print("La función f en 5 vale: ", f(5))
print("La función g en 1 y 2 vale: ", g(1, 2))
print("La funcion h en 6:", h(6))
print(evaluate(infix_postfix("3*2+1")))
print(s)
print(s(2, 3))
print(s.variables)
print(s(2))
print(h+s)
print()

t = 3+2*x
p = 3*x + 3*y + 3*x
print(t)
print(t.eval({"x": 3}))
print(p)
print(p.eval({"x": 2, "y": 3}))
print(p.eval({"x": 3}))

print(a)
print()
print(b)
print()
print(a*b)
print()
print(d + c)