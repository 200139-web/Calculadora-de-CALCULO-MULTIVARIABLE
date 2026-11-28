"""Bloque 4: integrales indefinidas y definidas (simples, dobles y triples)."""
import sympy as sp

from .comun import (VARIABLES, convertir, preguntar, limites, lista_variables,
                    mostrar, integrar_numerico)


def orden(texto):
    nombres = lista_variables(texto)
    if len(set(nombres)) != len(nombres):
        raise ValueError("no repita variables.")
    return nombres


def ejecutar():
    f = preguntar("Función f(x,y,z). Ejemplo: x*y*z", lambda s: convertir(s, "xyz"))
    nombres = preguntar("¿Respecto a qué variables? 1, 2 o 3 separadas por coma, en orden de "
                        "integración.\nEjemplos: x   o   x, y   o   x, y, z", orden)
    tramos, definida = [], None
    for i, nombre in enumerate(nombres):
        # Los límites solo pueden usar variables que aún no se han integrado
        externas = "".join(n for n in "xyz" if n not in nombres[:i + 1])

        def leer(texto):
            if not texto:
                if definida:
                    raise ValueError("esta integral es definida; escriba los límites.")
                return None
            if definida is False:
                raise ValueError("esta integral es indefinida; solo presione Enter.")
            return limites(texto, externas)

        if definida is False:
            break
        par = preguntar(f"Límites de {nombre}: 2 datos separados por coma, ej. 0, 1\n"
                        "(solo Enter = integral indefinida)" if i == 0 else
                        f"Límites de {nombre}: 2 datos separados por coma, ej. 0, 1", leer)
        definida = par is not None
        if definida:
            tramos.append((VARIABLES[nombre], *par))

    if not definida:
        resultado = f
        for nombre in nombres:
            resultado = sp.integrate(resultado, VARIABLES[nombre])
        mostrar("Integral indefinida (+ C)", resultado)
        return

    libres = set(f.free_symbols)
    for _, a, b in tramos:
        libres |= a.free_symbols | b.free_symbols
    numerica = libres <= {tramo[0] for tramo in tramos}
    if numerica:
        print(f"\nResultado ≈ {integrar_numerico(f, tramos):.8f}")
    # Exacta: con polinomios, o si el resultado queda en función de otra variable
    polinomios = all(e.is_polynomial() for e in [f] + [l for tr in tramos for l in tr[1:]])
    if polinomios or not numerica:
        exacto = f
        for tramo in tramos:
            exacto = sp.integrate(exacto, tramo)
        mostrar("Resultado exacto", sp.simplify(exacto))
