from pathlib import Path
from html import escape

from src.datos import matriculas, notas
from src.promedios import calcular_promedio


CARPETA = Path("documentos_generados")
CARPETA.mkdir(exist_ok=True)


def generar_constancia(estudiante: str):
    if estudiante not in matriculas:
        print("El estudiante no tiene matricula registrada.")
        return

    unidades_html = "".join(
        f"<li>{escape(unidad)}</li>"
        for unidad in matriculas[estudiante]
    )

    contenido = f"""
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Constancia de Matricula</title>
    </head>
    <body>
        <h1>ACADEMIAWEB</h1>
        <h2>CONSTANCIA DE MATRICULA</h2>
        <p>Estudiante: {escape(estudiante)}</p>
        <h3>Unidades matriculadas:</h3>
        <ul>{unidades_html}</ul>
        <p>Documento generado por AcademiaWeb.</p>
    </body>
    </html>
    """

    archivo = CARPETA / f"constancia_{estudiante.replace(' ', '_')}.html"
    archivo.write_text(contenido, encoding="utf-8")

    print(f"Constancia generada: {archivo}")


def generar_boleta(estudiante: str):
    if estudiante not in notas or not notas[estudiante]:
        print("No existen notas para generar la boleta.")
        return

    filas = ""

    for unidad, calificacion in notas[estudiante].items():
        promedio = (
            calificacion["parcial"] + calificacion["final"]
        ) / 2

        estado = "APROBADO" if promedio >= 11 else "DESAPROBADO"

        filas += f"""
        <tr>
            <td>{escape(unidad)}</td>
            <td>{calificacion['parcial']}</td>
            <td>{calificacion['final']}</td>
            <td>{promedio:.2f}</td>
            <td>{estado}</td>
        </tr>
        """

    promedio_general = calcular_promedio(estudiante)

    contenido = f"""
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Boleta de Notas</title>
    </head>
    <body>
        <h1>ACADEMIAWEB</h1>
        <h2>BOLETA DE NOTAS</h2>
        <p>Estudiante: {escape(estudiante)}</p>

        <table border="1" cellpadding="8">
            <tr>
                <th>Unidad</th>
                <th>Parcial</th>
                <th>Final</th>
                <th>Promedio</th>
                <th>Estado</th>
            </tr>
            {filas}
        </table>

        <h3>Promedio general: {promedio_general:.2f}</h3>
    </body>
    </html>
    """

    archivo = CARPETA / f"boleta_{estudiante.replace(' ', '_')}.html"
    archivo.write_text(contenido, encoding="utf-8")

    print(f"Boleta generada: {archivo}")
