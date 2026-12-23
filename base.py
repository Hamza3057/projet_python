import matplotlib.pyplot as plt
import numpy as np

print(
    "a = fonction x²\n"
    "b = fonction x³\n"
    "c = fonction sin(x)\n"
    "d = fonction cos(x)\n"
    "e = fonction exp(x)\n"
    "f = fonction ln(x)\n"
    "g = fonction 1/x"
)
choice = input(": ").strip().lower()

if choice == "a":
    ...

    x = np.linspace(-10, 10, 100)
    y = x ** 2
    plt.plot(x, y)
    plt.title("Fonction x²")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid()
    plt.show()
elif choice == "b":
    x = np.linspace(-10, 10, 100)
    y = x ** 3
    plt.plot(x, y)
    plt.title("Fonction x³")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid()
    plt.show() 
elif choice == "c":
    x = np.linspace(-10, 10, 100)
    y = np.sin(x)
    plt.plot(x, y)
    plt.title("Fonction sin(x)")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid()
    plt.show()
elif choice == "d":
    x = np.linspace(-10, 10, 100)
    y = np.cos(x)
    plt.plot(x, y)
    plt.title("Fonction cos(x)")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid()
    plt.show()
elif choice == "e":
    x = np.linspace(-10, 10, 100)
    y = np.exp(x)
    plt.plot(x, y)
    plt.title("Fonction exp(x)")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid()
    plt.show()
elif choice == "f":
    x = np.linspace(0.1, 10, 100)
    y = np.log(x)
    plt.plot(x, y)
    plt.title("Fonction ln(x)")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid()
    plt.show()
elif choice == "g":
    x = np.linspace(0.1, 10, 100)
    y = 1 / x
    plt.plot(x, y)
    plt.title("Fonction 1/x")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid()
    plt.show()