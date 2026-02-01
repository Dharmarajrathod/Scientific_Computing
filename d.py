from math import cos
import numpy as np
import matplotlib.pyplot as plt
from numpy import linspace, pi

x = linspace(0, 2*pi, 50)
y = np.cos(x)
plt.plot(x, y, 'r')
plt.xlabel('x axis')
plt.ylabel('y axis')
plt.title('Cosine wave')
plt.legend(['Cosine Curve'])
plt.annotate('local max', xy=(0, 1))
plt.show()
plt.savefig('cosine_wave.png')
    