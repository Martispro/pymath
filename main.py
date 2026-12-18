from .matrix import *
from .utilities import *
from .variables import *

x = var("x")
y = var("y")

a = matrix([[1, 2], [3, 4]])
b = identity(2)
c = matrix([[1, 2, 3]])
d = vector([1, 2, 3])

t = 3+2*x
p = 3*x + 3*y
print(t)
print(t.eval({"x": 3}))
print(p)
print(p.eval({"x": 2, "y": 3}))
print(p.eval({"x": 3}))
print(t.eval({x: p}))

print(a)
print()
print(b)
print()
print(a*b)
print()
print(d + c)