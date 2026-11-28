"""Bloque 1: área de la superficie z = f(x,y)."""
import numpy as np
import sympy as sp

from .comun import x, y, convertir, preguntar, limites, mostrar, integrar_numerico


def revisar_dominio(f, a, b, c, d):
    """Comprueba en una malla de puntos que f(x,y) sea real en la región."""
    ff = sp.lambdify((x, y), f, "numpy")
    for px in np.linspace(float(a), float(b), 22)[1:-1]:
        inicio, fin = float(c.subs(x, px)), float(d.subs(x, px))
        with np.errstate(all="ignore"):
            valores = ff(px, np.linspace(inicio, fin, 22)[1:-1])
        if not np.all(np.isfinite(valores)):
            raise ValueError("la función no está definida en toda esa región; cambie los límites.")


def ejecutar():
    f = preguntar("Función z = f(x,y). Ejemplo: x + y",
                  lambda s: convertir(s, "xy"))
    a, b = preguntar("Límites de x: 2 números separados por coma. Ejemplo: 0, 1", limites)
    c, d = preguntar("Límites de y: 2 datos separados por coma. Ejemplo: 0, 1  (o 0, x)",
                     lambda s: limites(s, "x"))
    revisar_dominio(f, a, b, c, d)
    dS = sp.sqrt(1 + sp.diff(f, x)**2 + sp.diff(f, y)**2)
    mostrar("Se integra sqrt(1 + fx^2 + fy^2)", dS)
    area = integrar_numerico(dS, [(y, c, d), (x, a, b)])
    print(f"\nÁrea ≈ {abs(area):.8f}")
