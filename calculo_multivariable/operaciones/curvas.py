"""Bloque 2: derivada, longitud de arco y curvatura de una curva."""
import sympy as sp

from .comun import t, convertir, preguntar, separar, limites, mostrar, integrar_numerico


def curva(texto):
    partes = separar(texto)
    if len(partes) != 3:
        raise ValueError("escriba 3 componentes separados por coma.")
    return sp.Matrix([convertir(p, "t") for p in partes])


def ejecutar():
    r = preguntar("Curva r(t): 3 componentes x, y, z separados por coma, usando t.\n"
                  "Ejemplo: cos(t), sin(t), t   (si es plana, ponga 0 en z)", curva)
    a, b = preguntar("Límites de t: 2 números separados por coma. Ejemplo: 0, 2*pi", limites)
    d1 = r.diff(t)
    d2 = r.diff(t, 2)
    rapidez = sp.sqrt(sp.simplify(d1.dot(d1)))
    mostrar("Derivada r'(t)", d1.T)
    longitud = integrar_numerico(rapidez, [(t, a, b)])
    print(f"\nLongitud de la curva ≈ {abs(longitud):.8f}")
    if rapidez == 0:
        print("Curvatura: no definida (la curva es un punto).")
    else:
        cruz = d1.cross(d2)
        kappa = sp.simplify(sp.sqrt(sp.simplify(cruz.dot(cruz))) / rapidez**3)
        mostrar("Curvatura k(t)", kappa)
