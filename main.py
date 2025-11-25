# main.py -- put your code here!

from machine import Pin, PWM, ADC
from time import sleep, ticks_ms

# Configuración del LED y sensor
leddimmer = PWM(Pin(5), freq=5000)
sensor = ADC(34)
sensor.atten(ADC.ATTN_11DB)
sensor.width(ADC.WIDTH_10BIT)

# Variables para detección de picos
umbral = 600  # Ajusta este valor según tu sensor
ultimo_valor = 0
ultimo_pico = 0
intervalos = []

while True:
    valor = sensor.read()
    leddimmer.duty(valor)

    # Detección de pico simple
    if valor > umbral and ultimo_valor <= umbral:
        ahora = ticks_ms()
        if ultimo_pico != 0:
            intervalo = ahora - ultimo_pico
            intervalos.append(intervalo)
            if len(intervalos) > 10:
                intervalos.pop(0)
            bpm = 60000 / (sum(intervalos) / len(intervalos))
            print("BPM:", round(bpm, 2))
        ultimo_pico = ahora
    ultimo_valor = valor
    sleep(0.01)