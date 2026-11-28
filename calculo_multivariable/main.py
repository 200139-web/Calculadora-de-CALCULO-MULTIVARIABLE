"""Calculadora de cálculo multivariable. Ejecutar: python main.py"""
from operaciones import areas, curvas, parametrizacion, integrales, derivadas, extremos
from operaciones.comun import AYUDA, VolverAlMenu

MENU = {
    "1": ("Cálculo de áreas", areas.ejecutar),
    "2": ("Cálculo de curvas", curvas.ejecutar),
    "3": ("Parametrización de funciones", parametrizacion.ejecutar),
    "4": ("Integrar", integrales.ejecutar),
    "5": ("Derivar", derivadas.ejecutar),
    "6": ("Máximos y mínimos", extremos.ejecutar),
}


def usar(nombre, operacion):
    """Mantiene al usuario en la misma operación hasta que pida el menú."""
    while True:
        print(f"\n--- {nombre.upper()} ---   (m = menú)")
        try:
            operacion()
        except VolverAlMenu:
            return
        except Exception as error:
            print(f"\nNo se pudo calcular: {error}")
        if input("\nEnter = otra vez en esta operación, m = menú\n> ").strip().lower() == "m":
            return


def main():
    print(AYUDA)
    try:
        while True:
            print("\n===== MENÚ =====")
            for clave, (nombre, _) in MENU.items():
                print(f"  {clave}. {nombre}")
            print("  0. Salir")
            opcion = input("Escriba un número del 0 al 6\n> ").strip()
            if opcion == "0":
                break
            if opcion in MENU:
                usar(*MENU[opcion])
            else:
                print("Opción no válida.")
    except (KeyboardInterrupt, EOFError):
        print()
    print("Hasta luego.")


if __name__ == "__main__":
    main()
