print("Nombre: YEISON ARNULFO MUNERA RODRIGUEZ")
print("Grupo: 213022A_2204")
print("Programa: Ingenieria en Telecomunicaciones")
print("Codigo fuente: Python")
print("_"*50)

sesiones = [
    [100010010, 240, 12],
    [100021010, 45, 2],
    [100032010, 150, 5],
    [100043010, 315, 21],
    [100054010, 80, 3]
]

def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

print("INFORME DE COMPROMISO DE SESIONES")
print("-" * 40)

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print(f"Cliente {id_cliente}: {clasificacion}")