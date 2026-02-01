from pylab import *
l = [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]
t = [0.90, 1.19, 1.30, 1.47, 1.58, 1.77, 1.83]


def sqr(arr):
    result = []
    for time in arr:
        result.append(time*time)
    return result


tsq = sqr(t)
print("Length of l:", len(l))
print("Length of t:", len(t))
print("Length of tsq:", len(tsq))
plot(l, tsq, label='Time Squared vs Length')
xlabel('Length (m)')
ylabel('Time Squared (s^2)')
title('Length vs Time Squared')
legend()
show()
