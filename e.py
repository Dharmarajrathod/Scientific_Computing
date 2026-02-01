import numpy as np
import matplotlib.pyplot as plt
from numpy import linspace, pi

y = linspace(0, 2*pi, 50)

# Figure 1: Sine
fig1 = plt.figure(1)
plt.plot(y, np.sin(y))
plt.xlabel('x axis')
plt.ylabel('y axis')
plt.title('Sine wave')
plt.legend(['Sine Curve'])
fig1.savefig('sine_wave.png')

# Figure 2: Cosine
fig2 = plt.figure(2)
plt.plot(y, np.cos(y))
plt.xlabel('x axis')
plt.ylabel('y axis')
plt.title('Cosine wave')
plt.legend(['Cosine Curve'])
fig2.savefig('cosine_wave.png')

plt.show()
