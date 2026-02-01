from pylab import *
x = linspace(-5*pi, 5*pi, 500)
y = np.sin(x)
y2 = x * np.sin(x)
y3 = x
y4 = -x

plt.plot(x, y, 'r', label='Sine Wave')
plt.plot(x, y2, 'g', label='X Sine Wave')
plt.plot(x, y3, 'b', label='y = x')
plt.plot(x, y4, 'y', label='y = -x')
plt.xlabel('x axis')
plt.ylabel('y axis')
plt.title('Multiple Functions Plot')
plt.legend()
plt.show()
plt.savefig('multiple_functions_plot.png')
