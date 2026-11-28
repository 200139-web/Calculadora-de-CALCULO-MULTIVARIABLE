"""Bloque 5: derivadas parciales."""
import sympy as sp

from .comun import VARIABLES, convertir, preguntar, lista_variables, mostrar


def ejecutar():
    f = preguntar("Función f(x,y,z). Ejemplo: x^2*y + z", lambda s: convertir(s, "xyz"))
    nombres = preguntar("¿Respecto a qué variable? Ejemplo: x\n"
                        "Para derivar varias veces sepárelas con coma: x, y\n"
                        "(solo Enter = las tres parciales por separado)",
                        lambda s: lista_variables(s) if s else None)
    if nombres is None:
        for n in "xyz":
            mostrar(f"df/d{n}", sp.diff(f, VARIABLES[n]))
    else:
        resultado = sp.diff(f, *(VARIABLES[n] for n in nombres))
        mostrar(f"Derivada respecto a {', '.join(nombres)}", resultado)
