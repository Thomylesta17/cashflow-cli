import csv
from collections import defaultdict

def cargar_gastos(filepath):
    gastos = []
    try:
        with open(filepath, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                gastos.append({
                    "fecha": row["fecha"],
                    "descripcion": row["descripcion"],
                    "categoria": row["categoria"],
                    "monto": float(row["monto"]),
                    "mes": row["fecha"][:7]
                })
    except FileNotFoundError:
        return None
    return gastos

def total_gastado(gastos):
    return sum(g["monto"] for g in gastos)

def promedio_mensual(gastos):
    meses = set(g["mes"] for g in gastos)
    return total_gastado(gastos) / len(meses) if meses else 0

def por_categoria(gastos):
    cats = defaultdict(float)
    for g in gastos:
        cats[g["categoria"]] += g["monto"]
    return dict(cats)

def por_mes(gastos):
    meses = defaultdict(float)
    for g in gastos:
        meses[g["mes"]] += g["monto"]
    return dict(meses)

def categoria_top(gastos):
    cats = por_categoria(gastos)
    return max(cats, key=cats.get)

def mes_top(gastos):
    meses = por_mes(gastos)
    return max(meses, key=meses.get)

def buscar_por_categoria(gastos, categoria):
    return [g for g in gastos if g["categoria"].lower() == categoria.lower()]

def agregar_gasto(filepath, fecha, descripcion, categoria, monto):
    with open(filepath, "a", newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([fecha, descripcion, categoria, monto])