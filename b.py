import numpy as np
import matplotlib.pyplot as plt
from numpy import linspace, pi

x = linspace(0, 2*pi, 50)
y = np.sin(x)

plt.plot(x, y)
plt.xlabel('x axis')
plt.ylabel('y axis')
plt.title('Sine wave')
plt.show()
