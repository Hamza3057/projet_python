import matplotlib.pyplot as plt
import numpy as np

x = np.arange(-11, 11)
plt.plot(x, x**2)
plt.plot(x, x**3)
plt.grid(True)
plt.show()