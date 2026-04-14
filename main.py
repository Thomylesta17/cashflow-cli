import analyzer
import display
import os

ARCHIVO = "data/gastos.csv"

def menu():
    display.header()
    print("  1. Ver resumen general")
    print("  2. Ver gastos por categoría")
    print("  3. Ver gastos por mes")
    print("  4. Buscar por categoría")
    print("  5. Agregar un gasto")
    print("  0. Salir")
    print()
    return input("  Elegí una opción: ").strip()

def main():
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        opcion = menu()

        gastos = analyzer.cargar_gastos(ARCHIVO)
        if gastos is None and opcion != "5":
            display.mensaje("No se encontró el archivo de gastos.", "error")
            input("\n  Presioná Enter para continuar...")
            continue

        if opcion == "1":
            total = analyzer.total_gastado(gastos)
            promedio = analyzer.promedio_mensual(gastos)
            cat_top = analyzer.categoria_top(gastos)
            mes = analyzer.mes_top(gastos)
            display.resumen(total, promedio, cat_top, mes)

        elif opcion == "2":
            cats = analyzer.por_categoria(gastos)
            display.tabla_categorias(cats)

        elif opcion == "3":
            meses = analyzer.por_mes(gastos)
            display.tabla_meses(meses)

        elif opcion == "4":
            cat = input("\n  Ingresá la categoría a buscar: ").strip()
            resultados = analyzer.buscar_por_categoria(gastos, cat)
            if resultados:
                display.separador(f"Resultados para '{cat}'")
                for g in resultados:
                    print(f"  {g['fecha']}  {g['descripcion']:<25} ${g['monto']:,.0f}")
                display.separador()
            else:
                display.mensaje(f"No se encontraron gastos en '{cat}'.", "warn")

        elif opcion == "5":
            display.separador("AGREGAR GASTO")
            fecha = input("  Fecha (YYYY-MM-DD): ").strip()
            descripcion = input("  Descripción: ").strip()
            categoria = input("  Categoría: ").strip()
            monto = input("  Monto: ").strip()
            analyzer.agregar_gasto(ARCHIVO, fecha, descripcion, categoria, float(monto))
            display.mensaje("Gasto agregado correctamente.", "ok")

        elif opcion == "0":
            display.mensaje("¡Hasta luego! 👋", "ok")
            break
        else:
            display.mensaje("Opción inválida.", "warn")

        input("\n  Presioná Enter para continuar...")

if __name__ == "__main__":
    main()