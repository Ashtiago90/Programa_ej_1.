# ==========================================
# PROYECTO FINAL: EVALUACIÓN DE COMPROMISO
# Problema Seleccionado: Problema 1
# Language: Python 3
# Estudiante: Santiago Salazar Astudillo
# ==========================================

def compromiso(duracion, clics):
    return "Alto" if duracion > 180 and clics > 8 else "Bajo" if duracion < 60 or clics < 3 else "Medio"

def generar_informe(sesiones):
    print("="*45)
    print("      INFORME DE COMPROMISO DE CLIENTES")
    print("="*45)
    print(f"{'ID CLIENTE':<15}{'CLASIFICACIÓN':<15}")
    print("-"*45)
    for id_cliente, duracion, clics in sesiones:
        print(f"{id_cliente:<15}{compromiso(duracion, clics):<15}")
    print("="*45)

if __name__ == "__main__":
    datos_sesiones = [
        ["CLI-101", 200, 10],
        ["CLI-102", 45, 5],
        ["CLI-103", 120, 5],
        ["CLI-104", 150, 2],
        ["CLI-105", 190, 4],
    ]
    generar_informe(datos_sesiones)
    