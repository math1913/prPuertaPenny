import serial
import time
from collections import deque
from write_xml import writeValor
import random

PUERTO = 'COM3'
BAUDIOS = 9600

COOLDOWN_GOLPE = 0.8  # tiempo minimo entre golpe y golpe
VENTANA_3_GOLPES = 2.5   # tiempo para dar los 3 golpes

VALOR_GOLPE = 1

ser = serial.Serial(PUERTO, BAUDIOS, timeout=1)
time.sleep(2)

golpes = deque()
ultimo_golpe_t = 0.0

print("Escuchando golpes...")

while True:
    linea = ser.readline().decode('utf-8', errors='ignore').strip()
    if not linea:
        continue

    try:
        valor = int(linea)
    except ValueError:
        continue

    ahora = time.time()

    # Cuenta golpe si llega el valor de detección y pasó el cooldown
    if valor == VALOR_GOLPE and (ahora - ultimo_golpe_t) >= COOLDOWN_GOLPE:
        ultimo_golpe_t = ahora
        golpes.append(ahora)
        print("golpe")
        # Elimina golpes viejos fuera de la ventana
        while golpes and (ahora - golpes[0] > VENTANA_3_GOLPES):
            golpes.popleft()

        # Si hay 3 golpes recientes -> condición cumplida
        if len(golpes) >= 3:
            #rand = random.randint(1,4)
            #writeValor(f"penny{rand}")
            time.sleep(0.3)
            writeValor("penny4")
            print("3 Golpes detectados")
            golpes.clear()