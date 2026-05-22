# Entradas: Matriz 4x6: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
# Proceso: Sumar horas de lunes a viernes para cada recurso. 
# Comparar suma > 40 → Sobretiempo, si no → Horario Estándar 
# Salidas: Nombre del recurso, total horas semanales, clasificación # 
# ===============================================================================

# ===============================================================================
# Fase 5 - Evaluación Final POA
# Problema 5: Cálculo de horas trabajadas y sobretiempo
# Autor: [Jorge Andres Bustos Rayo]
# ===============================================================================

# Módulo (función) para calcular total de horas y clasificar jornada
def calcular_jornada(horas_diarias):
    """
    Recibe una lista con las horas trabajadas de lunes a viernes.
    Retorna el total de horas y la clasificación de la jornada.
    """
    total_horas = sum(horas_diarias)
    
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"
    
    return total_horas, clasificacion


# Programa principal
def main():
    # Matriz con los datos de recursos y horas trabajadas por día
    # Formato: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    recursos = [
        ["Ana", 8, 8, 8, 8, 8],        # Total: 40 horas -> Estándar
        ["Luis", 9, 9, 8, 8, 10],      # Total: 44 horas -> Sobretiempo
        ["Carla", 7, 7, 7, 7, 7],      # Total: 35 horas -> Estándar
        ["Pedro", 10, 10, 9, 9, 9]     # Total: 47 horas -> Sobretiempo
    ]
    
    print("=" * 50)
    print("    REPORTE DE JORNADA LABORAL")
    print("=" * 50)
    print()
    
    # Recorrer cada recurso en la matriz
    for recurso in recursos:
        nombre = recurso[0]                    # Extraer nombre
        horas = recurso[1:6]                   # Extraer horas (lunes a viernes)
        
        total, clasificacion = calcular_jornada(horas)  # Llamar a la función
        
        # Mostrar resultados
        print(f"Recurso: {nombre}")
        print(f"  Horas trabajadas: {horas[0]}, {horas[1]}, {horas[2]}, {horas[3]}, {horas[4]}")
        print(f"  Total semanal: {total} horas")
        print(f"  Clasificación: {clasificacion}")
        print("-" * 40)
    
    print()
    print("=" * 50)
    print("Fin del reporte")


# Punto de entrada del programa
if __name__ == "__main__":
    main()