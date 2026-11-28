"""Bloque 3: parametrización de funciones."""
from .comun import x, y, t, u, v, convertir, preguntar


def parametrizar(f):
    """f(x) -> r(t) = (t, f(t), 0)    f(x,y) -> r(u,v) = (u, v, f(u,v))"""
    if y in f.free_symbols:
        return "u, v", (u, v, f.subs({x: u, y: v}, simultaneous=True))
    return "t", (t, f.subs(x, t), 0)


def ejecutar():
    f = preguntar("Función con x, o con x y y.\nEjemplos: x^2   o   x^2 + y^2",
                  lambda s: convertir(s, "xy"))
    parametros, r = parametrizar(f)
    print(f"\nr({parametros}) = ({r[0]}, {r[1]}, {r[2]})")
