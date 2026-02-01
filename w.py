from matplotlib.pylab import *
L, t = loadtxt('./circulate/pendulum.txt',  unpack=True)
tsq = t*t
A = array([L, ones_like(L)])
A = A.T
result = lstsq(A, tsq)
coef = result[0]
Tline = coef[0]*L + coef[1]
Tline.shape
plot(L, Tline, 'r')
plot(L, tsq, 'bo')
show()
