"""Bloque 6: máximos, mínimos y puntos silla (criterio de la matriz Hessiana)."""
import itertools

import numpy as np
import sympy as sp
from scipy.optimize import root

from .comun import convertir, preguntar

TOL = 1e-8


def clasificar(hessiana):
    valores = np.linalg.eigvalsh(np.array(hessiana, dtype=float))
    escala = max(1.0, np.max(np.abs(valores)))
    positivos = np.sum(valores > TOL * escala)
    negativos = np.sum(valores < -TOL * escala)
    if positivos == len(valores):
        return "MÍNIMO local"
    if negativos == len(valores):
        return "MÁXIMO local"
    if positivos and negativos:
        return "PUNTO SILLA"
    return "criterio no concluyente"


def puntos_numericos(grad, hess, variables):
    """Respaldo: busca raíces del gradiente desde varias semillas en [-5, 5]."""
    g = sp.lambdify(variables, grad, "numpy")
    h = sp.lambdify(variables, hess, "numpy")
    encontrados = []
    for semilla in itertools.product(np.linspace(-5, 5, 7), repeat=len(variables)):
        with np.errstate(all="ignore"):
            sol = root(lambda p: np.array(g(*p), float), semilla,
                       jac=lambda p: np.array(h(*p), float))
            residuo = np.linalg.norm(np.array(g(*sol.x), float))
        if (sol.success and residuo < 1e-8 and np.all(np.abs(sol.x) <= 5)
                and not any(np.allclose(sol.x, p, atol=1e-5) for p in encontrados)):
            encontrados.append(sol.x)
    return [dict(zip(variables, map(sp.Float, p))) for p in encontrados]


def analizar(f):
    """Devuelve (lista de (punto, valor, tipo), notas)."""
    variables = sorted(f.free_symbols, key=lambda s: s.name)
    if not variables:
        return [], ["La función es constante."]
    grad = [sp.diff(f, s) for s in variables]
    hess = sp.hessian(f, variables)
    notas = []

    try:
        soluciones = sp.solve(grad, variables, dict=True)
        if f.has(sp.sin, sp.cos, sp.tan):
            notas.append("Función periódica: solo se muestran soluciones representativas.")
    except NotImplementedError:
        soluciones = puntos_numericos(grad, hess.tolist(), variables)
        notas.append("Solución numérica: búsqueda limitada al intervalo [-5, 5].")

    resultados = []
    for sol in soluciones:
        if any(s not in sol or sol[s].free_symbols for s in variables):
            notas.append(f"Hay infinitos puntos críticos: {sol} (analícelos por separado).")
            continue
        valores = [sp.N(sol[s], 30, chop=True) for s in variables]
        if not all(val.is_real for val in valores):
            continue  # solución compleja
        sustitucion = dict(zip(variables, (sol[s] for s in variables)))
        valor = f.subs(sustitucion)
        # El punto debe estar en el dominio y anular realmente el gradiente
        numericos = dict(zip(variables, valores))
        comprobacion = [sp.N(d.subs(numericos), 20) for d in grad]
        if not all(c.is_real and abs(c) < 1e-6 for c in comprobacion):
            continue
        matriz = [[sp.N(c, 20, chop=True) for c in fila] for fila in hess.subs(numericos).tolist()]
        resultados.append((sustitucion, sp.simplify(valor), clasificar(matriz)))
    return resultados, notas


def ejecutar():
    f = preguntar("Función con 1, 2 o 3 variables (x, y, z). Ejemplo: x^3 - 3*x + y^2",
                  lambda s: convertir(s, "xyz"))
    resultados, notas = analizar(f)
    for nota in notas:
        print(nota)
    if not resultados:
        print("No se encontraron puntos críticos aislados donde el gradiente sea cero.")
    for punto, valor, tipo in resultados:
        coordenadas = ", ".join(f"{k} = {v}" for k, v in punto.items())
        print(f"\nPunto: {coordenadas}")
        print(f"  f = {valor}  ≈ {sp.N(valor, 8)}")
        print(f"  Clasificación: {tipo}")
