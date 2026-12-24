import matplotlib.pyplot as plt
import numpy as np

MENU = (
    "a = fonction x²\n"
    "b = fonction x³\n"
    "c = fonction sin(x)\n"
    "d = fonction cos(x)\n"
    "e = fonction exp(x)\n"
    "f = fonction ln(x)\n"
    "g = fonction 1/x\n"
    "h = fonction tan(x)\n"
    "i = fonction racine²"
)
VALID_CHOICES = ("a", "b", "c", "d", "e", "f", "g", "h", "i")


def demander_choix() -> str:
    while True:
        print(MENU)
        choice = input(": ").strip().lower()
        if choice in VALID_CHOICES:
            return choice
        print("Entrée invalide. Choisissez uniquement une lettre entre a et i.\n")


def tracer(x, y, titre):
    plt.plot(x, y)
    plt.title(titre)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid()
    plt.show()


choice = demander_choix()

if choice == "a":
    x = np.linspace(-10, 10, 100)
    y = x**2
    tracer(x, y, "Fonction x²")

elif choice == "b":
    x = np.linspace(-10, 10, 100)
    y = x**3
    tracer(x, y, "Fonction x³")

elif choice == "c":
    x = np.linspace(-10, 10, 100)
    y = np.sin(x)
    tracer(x, y, "Fonction sin(x)")

elif choice == "d":
    x = np.linspace(-10, 10, 100)
    y = np.cos(x)
    tracer(x, y, "Fonction cos(x)")

elif choice == "e":
    x = np.linspace(-10, 10, 100)
    y = np.exp(x)
    tracer(x, y, "Fonction exp(x)")

elif choice == "f":
    x = np.linspace(0.1, 10, 100)
    y = np.log(x)
    tracer(x, y, "Fonction ln(x)")

elif choice == "g":
    x = np.linspace(0.1, 10, 100)
    y = 1 / x
    tracer(x, y, "Fonction 1/x")

elif choice == "h":
    x = np.linspace(0.1, 10, 100)
    y = np.tan(x)
    tracer(x, y, "Fonction tan(x)")

elif choice == "i":
    x = np.linspace(0.1, 10, 100)
    y = np.sqrt(x)
    tracer(x, y, "Fonction racine²")