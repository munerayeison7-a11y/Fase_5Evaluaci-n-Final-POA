print("Nombre: YEISON ARNULFO MUNERA RODRIGUEZ")
print("Grupo: 213022A_2204")
print("Programa: Ingenieria en Telecomunicaciones")
print("Codigo fuente: Python; GitHub; ")
print("_"*50)

# Matriz de sesiones
sesiones = [
    [1035226463, 240, 12],
    [1035881828, 45, 3],
    [1035877012, 150, 5],
    [1000172351, 310, 10],
    [90111757363, 80, 8]
]

# Función para clasificar el compromiso
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# Generación del informe
print("INFORME DE COMPROMISO DE SESIONES")
print("-" * 40)

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print(f"Cliente {id_cliente}: {clasificacion}")