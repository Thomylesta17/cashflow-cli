RESET = "\033[0m"
BOLD = "\033[1m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
WHITE = "\033[97m"

def header():
    print(f"""
{CYAN}{BOLD}╔══════════════════════════════════════╗
║        💸 CASHFLOW CLI v1.0          ║
║     Analizador de Gastos Personal    ║
╚══════════════════════════════════════╝{RESET}
""")

def separador(titulo=""):
    if titulo:
        print(f"\n{YELLOW}{BOLD}─── {titulo} ───{RESET}")
    else:
        print(f"{YELLOW}{'─' * 40}{RESET}")

def resumen(total, promedio, categoria_top, mes_top):
    separador("RESUMEN GENERAL")
    print(f"  {WHITE}Total gastado:      {GREEN}{BOLD}${total:,.0f}{RESET}")
    print(f"  {WHITE}Promedio mensual:   {GREEN}{BOLD}${promedio:,.0f}{RESET}")
    print(f"  {WHITE}Categoría top:      {RED}{BOLD}{categoria_top}{RESET}")
    print(f"  {WHITE}Mes más caro:       {RED}{BOLD}{mes_top}{RESET}")
    separador()

def tabla_categorias(categorias):
    separador("GASTOS POR CATEGORÍA")
    for cat, total in sorted(categorias.items(), key=lambda x: x[1], reverse=True):
        barra = "█" * int(total / 5000)
        print(f"  {WHITE}{cat:<15}{GREEN} ${total:>10,.0f}  {CYAN}{barra}{RESET}")
    separador()

def tabla_meses(meses):
    separador("GASTOS POR MES")
    for mes, total in sorted(meses.items()):
        barra = "█" * int(total / 5000)
        print(f"  {WHITE}{mes:<12}{GREEN} ${total:>10,.0f}  {CYAN}{barra}{RESET}")
    separador()

def mensaje(texto, tipo="info"):
    colores = {"info": CYAN, "ok": GREEN, "error": RED, "warn": YELLOW}
    color = colores.get(tipo, WHITE)
    print(f"  {color}{BOLD}{texto}{RESET}")