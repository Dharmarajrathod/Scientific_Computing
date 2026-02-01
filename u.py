from pylab import *
x = loadtxt('data.txt')
print(x.shape)
x, y = loadtxt('data.txt', unpack=True)
print(x.shape, y.shape)
plot(x, y*y, 'ro')
show()
