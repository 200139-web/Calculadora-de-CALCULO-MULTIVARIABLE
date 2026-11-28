"""Lectura de datos y utilidades compartidas por todas las operaciones."""
import re
import warnings

import numpy as np
import sympy as sp
from scipy.integrate import IntegrationWarning, nquad
from sympy.parsing.sympy_parser import (convert_xor, implicit_multiplication,
                                        parse_expr, standard_transformations)

x, y, z, t, u, v = sp.symbols("x y z t u v", real=True)
VARIABLES = {s.name: s for s in (x, y, z, t, u, v)}
FUNCIONES = {
    "sin": sp.sin, "sen": sp.sin, "cos": sp.cos, "tan": sp.tan,
    "asin": sp.asin, "acos": sp.acos, "atan": sp.atan,
    "sinh": sp.sinh, "cosh": sp.cosh, "tanh": sp.tanh,
    "exp": sp.exp, "log": sp.log, "ln": sp.log, "sqrt": sp.sqrt,
    "abs": sp.Abs, "pi": sp.pi, "e": sp.E,
}
TRANSFORMACIONES = standard_transformations + (implicit_multiplication, convert_xor)

AYUDA = """CÓMO ESCRIBIR
  Varios datos se separan con COMA:   0, 1
  La diagonal / significa DIVISIÓN:   x/2
  Decimales con PUNTO:                0.5
  Potencia: x^2     Multiplicación: x*y   (no escriba xy)
  Funciones: sin(x) cos(x) tan(x) exp(x) ln(x) sqrt(x)    Constante: pi
  Escriba m en cualquier pregunta para volver al menú."""


class VolverAlMenu(Exception):
    pass


def convertir(texto, permitidas="xyztuv"):
    """Convierte texto en una expresión de SymPy, validando los nombres usados."""
    texto = texto.strip()
    if not texto:
        raise ValueError("la entrada está vacía.")
    if not re.fullmatch(r"[A-Za-z0-9+\-*/^(). ,]+", texto) or re.search(r"\.\s*[A-Za-z_]", texto):
        raise ValueError("la expresión contiene caracteres no permitidos.")
    # Se ignora la notación científica (1e-3) al revisar los nombres
    sin_numeros = re.sub(r"(?<![A-Za-z])\d+(\.\d*)?([eE][+-]?\d+)?", " ", texto)
    for nombre in re.findall(r"[A-Za-z]+", sin_numeros):
        if nombre not in FUNCIONES and nombre not in list(permitidas):
            raise ValueError(f"nombre no permitido: '{nombre}'. "
                             f"Variables válidas aquí: {', '.join(permitidas) or 'ninguna'}.")
    locales = {**FUNCIONES, **{n: VARIABLES[n] for n in permitidas}}
    expr = parse_expr(texto, local_dict=locales, transformations=TRANSFORMACIONES)
    if not isinstance(expr, sp.Expr):
        raise ValueError("escriba una sola expresión.")
    return expr


def preguntar(mensaje, interpretar):
    """Repite la MISMA pregunta hasta que la respuesta sea válida."""
    while True:
        texto = input(f"{mensaje}\n> ").strip()
        if texto.lower() == "m":
            raise VolverAlMenu
        try:
            return interpretar(texto)
        except Exception as error:
            detalle = error if isinstance(error, ValueError) else "revise la escritura (paréntesis y signos)."
            print(f"  Dato no válido: {detalle} Intente otra vez.")


def separar(texto):
    """Separa por las comas que no están dentro de paréntesis."""
    texto = texto.strip()
    # Permite escribir toda la lista entre paréntesis: (a, b, c)
    if texto.startswith("(") and texto.endswith(")"):
        nivel = 0
        for i, caracter in enumerate(texto):
            nivel += (caracter == "(") - (caracter == ")")
            if nivel == 0:
                break
        if i == len(texto) - 1:
            texto = texto[1:-1]
    partes, actual, nivel = [], "", 0
    for caracter in texto:
        nivel += (caracter == "(") - (caracter == ")")
        if caracter == "," and nivel == 0:
            partes.append(actual.strip())
            actual = ""
        else:
            actual += caracter
    partes.append(actual.strip())
    return partes


def limites(texto, permitidas=""):
    """Interpreta 'inferior, superior'."""
    partes = separar(texto)
    if len(partes) != 2:
        raise ValueError("escriba 2 datos separados por coma, ej. 0, 1.")
    resultado = [convertir(p, permitidas) for p in partes]
    for valor in resultado:
        if not valor.free_symbols and not (valor.is_real and valor.is_finite):
            raise ValueError("los límites deben ser números reales finitos.")
    return resultado


def lista_variables(texto):
    nombres = [p.lower() for p in separar(texto)]
    if any(n not in ("x", "y", "z") for n in nombres):
        raise ValueError("solo puede usar x, y, z separadas por coma.")
    return nombres


def mostrar(titulo, expr):
    print(f"\n{titulo}:")
    sp.pprint(expr, use_unicode=False)


def integrar_numerico(integrando, limites):
    """Integral definida numérica de 1, 2 o 3 variables.

    limites: lista [(variable, inferior, superior), ...] de la más interna a la
    más externa. Cada límite puede depender de las variables más externas.
    """
    variables = [lim[0] for lim in limites]
    for i, (var, a, b) in enumerate(limites):
        sobrantes = (a.free_symbols | b.free_symbols) - set(variables[i + 1:])
        if sobrantes:
            raise ValueError(f"los límites de {var} solo pueden depender de variables externas.")
    faltan = integrando.free_symbols - set(variables)
    if faltan:
        raise ValueError(f"faltan límites para: {', '.join(map(str, faltan))}")

    f = sp.lambdify(variables, integrando, modules=["scipy", "numpy"])
    rangos = []
    for i, (_, a, b) in enumerate(limites):
        fa = sp.lambdify(variables[i + 1:], a, modules=["scipy", "numpy"])
        fb = sp.lambdify(variables[i + 1:], b, modules=["scipy", "numpy"])
        rangos.append(lambda *args, fa=fa, fb=fb: (float(fa(*args)), float(fb(*args))))

    with warnings.catch_warnings(record=True) as avisos:
        warnings.simplefilter("always")
        valor, error = nquad(f, rangos)
    if not np.isfinite(valor):
        raise ValueError("la integral no existe en ese dominio (revise los límites).")
    if any(issubclass(a.category, IntegrationWarning) for a in avisos):
        print("AVISO: resultado NO confiable; la integral puede ser divergente.")
    return valor
