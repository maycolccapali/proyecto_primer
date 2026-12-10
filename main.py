pantalla_principal: str = """
------------------------------------------------
--------- BIENVENIDOS A ACADEMIAWEB -------------
       SISTEMA DE MATRICULA Y NOTAS
------------------------------------------------
Flujo: Usuario -> Matricula -> Notas -> Promedios -> Documentos

1. Gestionar matricula
2. Registrar notas
3. Consultar notas
4. Calcular promedio final
5. Generar constancia de matricula
6. Generar boleta de notas
7. Salir
------------------------------------------------
"""

print(pantalla_principal)

opcion: int = int(input("Elige una opcion (1-7): "))

if opcion == 1:
    print("\n--- MODULO DE MATRICULA ---")
    estudiante: str = input("Nombre del estudiante: ")

    mostrar_unidades(estudiante)

    registrar_matricula(estudiante)

elif opcion == 2:
    print("\n--- REGISTRO DE NOTAS ---")
    docente: str = input("Nombre del docente: ")
    estudiante: str = input("Nombre del estudiante: ")

    registrar_notas(docente, estudiante)

elif opcion == 3:
    print("\n--- CONSULTA DE NOTAS ---")
    estudiante: str = input("Nombre del estudiante: ")

    consultar_notas(estudiante)

elif opcion == 4:
    print("\n--- CALCULO DE PROMEDIO ---")
    estudiante: str = input("Nombre del estudiante: ")

    promedio = calcular_promedio(estudiante)

    print("Promedio final:", promedio)

elif opcion == 5:
    print("\n--- CONSTANCIA DE MATRICULA ---")
    estudiante: str = input("Nombre del estudiante: ")

    generar_constancia(estudiante)

elif opcion == 6:
    print("\n--- BOLETA DE NOTAS ---")
    estudiante: str = input("Nombre del estudiante: ")

    generar_boleta(estudiante)

elif opcion == 7:
    print("Gracias por utilizar AcademiaWeb. Saliendo...")

else:
    print("Opcion no valida. Intenta nuevamente.")
