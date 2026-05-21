import numpy as np

l = np.arange(1,21)

print(l[3:])
print(l[:3])
print(l[:-3])
print(l[-3:])
print(l[3:15])
print(max(l))
l = l.reshape(4,5)
print(l)
print(l[:2,2:])
print(max(l[:,0:1]))