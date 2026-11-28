CALCULADORA DE CÁLCULO MULTIVARIABLE

Instalación:  pip install -r requirements.txt
Ejecución:    python main.py

Varios datos se separan con coma. La diagonal / significa división.
Escriba m para volver al menú.

Ejemplos:
  1. Áreas:            x + y ; x: 0, 1 ; y: 0, 1                  -> 1.7320508
  2. Curvas:           cos(t), sin(t), t ; t: 0, 2*pi             -> longitud 8.8857659
  3. Parametrización:  x^2 + y^2                                  -> (u, v, u^2+v^2)
  4. Integrar:         x*y*z ; x, y, z ; 0, 1 en cada una         -> 1/8
  5. Derivar:          x^2*y + z ; x                              -> 2xy
  6. Máx. y mín.:      x^3 - 3*x + y^2                            -> mínimo (1,0), silla (-1,0)

Áreas, longitudes e integrales definidas se calculan numéricamente.
