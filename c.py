import numpy as np
import matplotlib.pyplot as plt
from numpy import linspace, pi

y = linspace(0, 2*pi, 50)
x = np.sin(y)
plt.plot(x, y)
plt.xlabel('x axis')
plt.ylabel('y axis')
plt.title('Sine wave')
plt.legend(['Sine Curve'])
plt.show()
