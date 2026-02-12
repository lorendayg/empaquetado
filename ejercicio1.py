estudiantes = [
    ("Ana", 85, 90, 78, 92),
    ("Luis", 88, 76, 95),
    ("Carlos", 100, 98),
    ("María", 70, 80, 75, 85, 90)
]

resultados = {}

# Recorremos y separamos con unpacking extendido
for estudiante in estudiantes:
    nombre, *calificaciones = estudiante

    promedio = sum(calificaciones) / len(calificaciones)
    maximo = max(calificaciones)
    minimo = min(calificaciones)

    resultados[nombre] = {
        "promedio": promedio,
        "max": maximo,
        "min": minimo
    }

# Determinar el estudiante con promedio más alto usando unpacking
mayor = max(resultados.items(), key=lambda item: item[1]["promedio"])
nombre_ganador, datos_ganador = mayor  # unpacking

print("Resultados:")
print(resultados)

print("\nEstudiante con mejor promedio:")
print(nombre_ganador, datos_ganador)
