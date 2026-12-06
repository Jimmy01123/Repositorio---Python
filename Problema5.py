# Evaluación final POA
# Nombre: Jimmy Brandon Benavides Barbosa
# Grupo: 213022B - 2024
# Programa: Ingeniería de sistemas 
# Código fuente: Autoría propia 

"""Enunciado: Una matriz registra las horas trabajadas por un equipo
durante la semana con el siguiente formato:
[Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
Se requiere calcular el total de horas semanales por persona y clasificar
su jornada laboral.
Requisitos de desarrollo
• Matriz:
Crear una matriz con 4 recursos, registrando las horas trabajadas
cada día (valores numéricos).
• Módulos:
Implementar una función que:
o Calcule la suma total de horas semanales por recurso.
o Clasifique la jornada laboral.
• Lógica de negocio:
o Si el total de horas semanales es mayor a 40, clasificar como
“Sobretiempo”.
o Si no excede el umbral, clasificar como “Horario estándar”.
• Salida:
Mostrar el nombre de cada recurso, el total de horas semanales
trabajadas y la clasificación de su jornada."""

# Primero definimos la función que procesará la matriz
# Cada fila de la matriz tiene el formato: 
# [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]


def procesar_horas_semanales (matriz):
    # Segundo usamos un ciclo para recorrer fila por fila
    resumen = []

    for fila in matriz:

        nombre = fila [0]

        horas_semana = fila [1:]
    # Tercero: Sumamos las horas trabajadas.    
        total_horas = sum (horas_semana)
    # Cuarto: Colocamos el condicional para clasificar la jornada laboral.
        if total_horas > 40:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario estándar"
    # Se guarda en una tupla.         
        resumen.append ((nombre, total_horas, clasificacion))

    return resumen
    # Quinto: Creáremos la matriz con 4 valores.
horas_equipo = [
    ["Jimmy", 8, 8, 8, 8, 8],
    ["Daniela", 10, 9, 8, 9, 8],
    ["Juan", 7, 8, 7, 8, 6],
    ["María", 8, 9, 8, 8.5, 8]
]
    # Llamamos la matriz 
resultados = procesar_horas_semanales (horas_equipo)

    # Sexto: Imprimimos el resultado final. 
print ("Reporte Semanal de Jornada Laboral")
for nombre, total_horas, clasificacion in resultados:
    print (f"{nombre}: {total_horas} horas - {clasificacion}")