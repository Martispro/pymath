from .matrix import *
from .utilities import *
from .variables import *

x = var("x")

a = matrix([[1, 2], [3, 4]])
b = identity(2)
c = matrix([[1, 2, 3]])
d = vector([1, 2, 3])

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