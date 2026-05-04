import pyautogui as pg
import time

# Solicita número de mensajes
while True:
    entrada = input("¿Cuántos mensajes quieres enviar?: ")
    if entrada.isdigit():
        mensajes = int(entrada)
        break
    else:
        print("Por favor, ingresa un número entero válido.")

# Texto a enviar
texto = "ya caiño perdon"

# Tiempo para que coloques el cursor en el chat
print("Tienes 5 segundos para colocar el cursor en el chat de WhatsApp Web...")
time.sleep(5)

# Envío automático
for i in range(mensajes):
    pg.write(f"{i+1}. {texto}")
    pg.press('enter')




















