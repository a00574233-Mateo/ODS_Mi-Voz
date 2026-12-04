from datetime import datetime
import os

ARCHIVO = "historial_uso.txt"


def registrar_uso(categoria, palabra):
    ahora = datetime.now()
    fecha = ahora.strftime("%d/%m/%Y")
    hora = ahora.strftime("%H:%M:%S")

    linea =( f"{fecha} | {hora} | {categoria} | {palabra}\n")

    with open(ARCHIVO, "a", encoding="utf-8") as archivo:
        archivo.write(linea)


def obtener_estadisticas():
    if not os.path.exists(ARCHIVO):
        return (0, 0, 0, 0, 0, "Ninguna aún", 0, "Sin datos",
                "Sin registros", "Sin registros", "Aún no se ha tocado ningún botón hoy.")

    with open(ARCHIVO, "r", encoding="utf-8") as archivo:
        lineas = archivo.readlines()

    total = 0
    comida = 0
    sociable = 0
    ayuda = 0
    bano = 0
    alertas_sensoriales = 0

    manana = 0
    tarde = 0
    noche = 0

    primera_hora = "Sin registros"
    ultima_hora = "Sin registros"

    conteo_palabras = {}
    lista_historial = []

    for linea in lineas:
        partes = linea.strip().split(" | ")

        if len(partes) == 4:
            fecha, hora, categoria, palabra = partes
        elif len(partes) == 3:
            fecha = "Hoy"
            hora, categoria, palabra = partes
        else:
            continue

        total += 1
        if total == 1:
            primera_hora = hora
        ultima_hora = hora

        if categoria == "Comida":
            comida += 1
        elif categoria == "Sociable":
            sociable += 1
        elif categoria == "Ayuda":
            ayuda += 1
        elif categoria == "Baño":
            bano += 1

        if palabra in ["Mucho ruido", "Tengo dolor", "Ayuda urgente"]:
            alertas_sensoriales += 1

        hora_numero = int(hora.split(":")[0])
        if hora_numero < 12:
            manana += 1
        elif hora_numero < 19:
            tarde += 1
        else:
            noche += 1

        conteo_palabras[palabra] = conteo_palabras.get(palabra, 0) + 1
        lista_historial.append(f"{fecha} ({hora})  -  {categoria}: {palabra}")

    if total == 0:
        return (0, 0, 0, 0, 0, "Ninguna aún", 0, "Sin datos",
                "Sin registros", "Sin registros", "Aún no se ha tocado ningún botón hoy.")

    palabra_mas_usada = "Ninguna aún"
    mayor_cantidad = 0
    for palabra, cantidad in conteo_palabras.items():
        if cantidad > mayor_cantidad:
            mayor_cantidad = cantidad
            palabra_mas_usada = f"{palabra} ({mayor_cantidad} veces)"

    if tarde > manana and tarde >= noche:
        franja_activa = f"Tarde ({tarde})"
    elif noche > manana and noche > tarde:
        franja_activa = f"Noche ({noche})"
    else:
        franja_activa = f"Mañana ({manana})"

    historial_texto = "\n".join(lista_historial[::-1]) + "\n"

    return (total, comida, sociable, ayuda, bano,
            palabra_mas_usada, alertas_sensoriales, franja_activa,
            primera_hora, ultima_hora, historial_texto)


def reiniciar_estadisticas():
    if os.path.exists(ARCHIVO):
        os.remove(ARCHIVO)


#Este archivo no es una ventana que vea el niño. 
#Es la parte que guarda y analiza todo lo que toca en la app. Gracias a él, los papás y maestros pueden ver en el panel de estadísticas qué pide más el niño, a qué hora se comunica más y si hubo alertas de dolor, ruido o urgencia.

#Cuando el niño toca un botón, la función registrar_uso() toma la fecha y la hora con datetime.now() y escribe una línea en el archivo historial_uso.txt con la fecha, la hora, la categoría y la palabra
#Usamos el modo "a" para que cada registro se agregue al final sin borrar los anteriores. La función obtener_estadisticas() lee todas las líneas, las separa con split(" | ") y va contando el total, 
#cuántas veces se usó cada categoría, cuántas alertas hubo y si fue en la mañana, la tarde o la noche.
#Con un diccionario cuenta cuántas veces se repitió cada palabra para sacar la más usada, y arma el historial con lo más reciente primero usando [::-1].
#Si el archivo no existe o está vacío, regresa todo en cero para que la app no truene.
#Por último, reiniciar_estadisticas() borra el archivo con os.remove() para empezar de cero.



