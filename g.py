from pylab import *
x = linspace(-10*pi, 10*pi, 1000)
y = sin(x)
y2 = x * sin(x)
y3 = x
y4 = -x
plot(x, y, 'r', label='Sine Wave')
plot(x, y2, 'g', label='X Sine Wave')
plot(x, y3, 'b', label='y = x')
plot(x, y4, 'y', label='y = -x')
xlabel('x axis')
ylabel('y axis')
title('Multiple Functions Plot')
legend()
show()
