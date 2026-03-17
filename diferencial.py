import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

print("--------------------------------------")
print("OPTIMIZACIÓN DE RECURSOS DE PRODUCCIÓN")
print("--------------------------------------")

precio = float(input("Precio de venta por producto: "))
materia_prima = float(input("Costo de materia prima por producto: "))
maquinaria = float(input("Costo de maquinaria por producto: "))
trabajadores = float(input("Costo de trabajadores por producto: "))
costos_fijos = float(input("Costos fijos: "))

x = sp.symbols('x')

print("\n Definimos las funciones")

ingresos = precio * x
print("Función de ingresos R(x) =", ingresos)

costos = (materia_prima + maquinaria + trabajadores) * x + costos_fijos
print("Función de costos C(x) =", costos)

ganancia = -x**2 + 20*x -64
print("Función de ganancia G(x) =", ganancia)

print("\n Calculamos la derivada")

derivada = sp.diff(ganancia, x)
print("G'(x) =", derivada)

print("\n Buscamos el punto óptimo")

optimo = sp.solve(derivada, x)

if optimo:
    optimo = optimo[0]
    print("Producción óptima:", optimo)

    ganancia_max = ganancia.subs(x, optimo)
    print("Ganancia máxima:", ganancia_max)
else:
    print("No se encontró un punto óptimo")

print("\n Dibujando gráfica...")


funcion = sp.lambdify(x, ganancia, "numpy")


x_vals = np.linspace(0, 30, 100)
y_vals = funcion(x_vals)

plt.plot(x_vals, y_vals)
plt.xlabel("Cantidad producida")
plt.ylabel("Ganancia")
plt.title("Gráfica de la función de ganancia")

if optimo:
    plt.scatter(optimo, float(ganancia_max))
    plt.text(optimo, float(ganancia_max), " Punto óptimo")

plt.show()