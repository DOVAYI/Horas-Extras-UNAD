"""
Curso: Fundamentos de Programación - UNAD (Código: 213022)
Fase 5 - Evaluación Final POA
Problema 5: Registro dinámico de horas y clasificación de jornada laboral
Estudiante: Luis Alfredo Romero Cuello
Grupo: 213022A_2204
"""

UMBRAL_HORAS_ESTANDAR = 40.0
DIAS_SEMANA = ("Lunes", "Martes", "Miércoles", "Jueves", "Viernes")

"4"
def validar_nombre(texto: str) -> bool:
    """Verifica que el nombre contenga caracteres válidos y no sea solo números."""
    texto_limpio = texto.strip()
    if not texto_limpio or texto_limpio.isdigit():
        return False
    return True

"3"
def solicitar_nombre(numero_recurso: int) -> str:
    """Solicita y valida el nombre del colaborador hasta que sea correcto."""
    while True:
        nombre = input(f"\nIngrese el nombre del colaborador #{numero_recurso}: ").strip()
        if validar_nombre(nombre):
            return nombre
        print(" [!] Error: El nombre no puede estar vacío ni contener únicamente números.")

"5"
def solicitar_horas_dia(dia: str) -> float:
    """Solicita y valida las horas trabajadas en un día específico (rango 1.0 a 24.0)."""
    while True:
        entrada = input(f"  -> Horas trabajadas el {dia} (1 - 24): ")
        try:
            horas = float(entrada)
            if 1.0 <= horas <= 24.0:
                return round(horas, 2)
            print(" [!] Rango no válido: Debe ingresar un valor entre 1.0 y 24.0 horas.")
        except ValueError:
            print(" [!] Tipo de dato no válido: Ingrese un valor numérico (ej: 8 o 8.5).")

"2"
def capturar_colaborador(numero_recurso: int) -> list:
    """Recolecta los datos completos de una semana para un colaborador."""
    nombre = solicitar_nombre(numero_recurso)
    registro_semanal = [nombre]

    for dia in DIAS_SEMANA:
        horas = solicitar_horas_dia(dia)
        registro_semanal.append(horas)

    return registro_semanal

"1"
def capturar_datos_equipo(minimo_recursos: int = 4) -> list:
    
    matriz_equipo = []
    print("\n" + "=" * 65)
    print(f"   CAPTURA DE DATOS: REGISTRO DE COLABORADORES (Mínimo {minimo_recursos})")
    print("=" * 65)

    contador = 1
    while True:
        colaborador = capturar_colaborador(contador)
        matriz_equipo.append(colaborador)
        contador += 1

        if len(matriz_equipo) >= minimo_recursos:
            opcion = input("\n¿Desea registrar otro colaborador? (s/n): ").strip().lower()
            if opcion != 's':
                break

    return matriz_equipo

"7"
def calcular_total_horas(horas_semana: list) -> float:
    """Calcula la sumatoria total de horas a partir de una sublista de días."""
    return round(sum(horas_semana), 2)

"8"
def clasificar_jornada(total_horas: float, umbral: float = UMBRAL_HORAS_ESTANDAR) -> str:
    """Determina si el colaborador realizó sobretiempo o cumplió horario estándar."""
    if total_horas > umbral:
        return "Sobretiempo"
    return "Horario estándar"

"9"
def imprimir_fila_informe(nombre: str, total_horas: float, estado: str) -> None:
    """Imprime una fila formateada dentro del reporte final."""
    print(f"{nombre:<22} | {total_horas:>8.1f} hrs  | {estado}")

"6"
def mostrar_informe_final(matriz: list) -> None:
    """Genera la presentación tabular final consolidando los cálculos."""
    print("\n" + "=" * 65)
    print("      REPORTE FINAL DE JORNADAS LABORALES Y CONTROL DE HORAS")
    print("=" * 65)
    print(f"{'COLABORADOR':<22} | {'TOTAL HORAS':<13} | {'ESTADO DE JORNADA'}")
    print("-" * 65)

    for fila in matriz:
        nombre = fila[0]
        horas_diarias = fila[1:6]

        total_semanal = calcular_total_horas(horas_diarias)
        clasificacion = clasificar_jornada(total_semanal)
        imprimir_fila_informe(nombre, total_semanal, clasificacion)

    print("=" * 65 + "\n")

"0"
def main() -> None:
    """Función principal que coordina la captura y el procesamiento del informe."""
    matriz_horas = capturar_datos_equipo(minimo_recursos=4)
    mostrar_informe_final(matriz_horas)


if __name__ == "__main__":
    main()