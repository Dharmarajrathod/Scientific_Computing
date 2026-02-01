from numpy import *
a = array([[1, 2, 3, 4],
           [5, 6, 7, 8]])
print(a[0, 0], a[-1, -1])
print(a.shape)
print(a.ndim)
print(a.size)
print(a.dtype)
a[1, 1] = 20
print(a)
a[1] = 0
print(a)
