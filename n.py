from pylab import *

import timeit


t = range(10000)
t = array(t)
print("Length of t:", len(t))


def sqr(arr):
    result = []
    for time in arr:
        result.append(time*time)
    return result


print(timeit.timeit(sqr(t)))
