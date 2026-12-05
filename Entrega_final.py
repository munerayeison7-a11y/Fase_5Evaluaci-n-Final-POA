# Matriz de sesiones
sesiones = [
    [101, 240, 12],
    [102, 45, 2],
    [103, 150, 5],
    [104, 300, 10],
    [105, 80, 2]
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