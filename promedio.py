from src.datos import notas


def calcular_promedio(estudiante: str):
    if estudiante not in notas or not notas[estudiante]:
        print("El estudiante no tiene notas registradas.")
        return 0.0

    total = 0
    cantidad = 0

    print(f"\nPromedios de {estudiante}:")

    for unidad, calificacion in notas[estudiante].items():
        parcial = calificacion["parcial"]
        final = calificacion["final"]

        promedio = (parcial + final) / 2

        print(f"{unidad}: {promedio:.2f}")

        total += promedio
        cantidad += 1

    promedio_general = total / cantidad

    print(f"\nPromedio general: {promedio_general:.2f}")

    return round(promedio_general, 2)
