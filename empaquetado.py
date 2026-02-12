
datos = [1,2,3,4,5]
print(f"Lista original: {datos}")
#solucionar el problema
"""1-copia_datos = []
for i in datos:
    copia_datos.append(i)"""
#2
copia_datos = [*datos]
#forma adecuada de hacer una copia de una lista con desempaquetado
print(*datos)
print(f"Lista 2: {copia_datos}")
#saca referencia con la memoria
#cuando se copia, copia la referencia de memoria
copia_datos.append(6)
print(f"Lista original ID {id(datos)}, contenido: {datos}")
print(f"Lista 2 ID{id(copia_datos)} contenido: {copia_datos}")

#recibe lista de informacion o n cantidad de parametros y se convierte en tupla
def impresion_nombre(*nombres):
    #print(f"Los nombres son: {nombres}")
    #para desempaquetar y quitar la tupla
    print(f"Los nombres son:",*nombres)
impresion_nombre("diego","michiote","yeda","aylin")
#crear un diccionario sin la estructura de un diccionario
def impresion_datos(**data):
    print(f"los datos son: {data}")
    
impresion_datos(nombre="diego",tel=5541875692,carrera="sistemas")
diccionario_datos= {
    "marca":"DELL",
    "modelo":"z7080",
    "fecha":"hoy"}
copia_diccionario ={**diccionario_datos}
impresion_datos(**diccionario_datos)

