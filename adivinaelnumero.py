import random

print("bienvenido al juego 'adivina el numero'")

while True:
    numero = random.randint(1, 100)
    
    while True:
        adivina = int(input("adivina un numero del 1 al 100: "))
        diferencia = abs(adivina - numero)

        if diferencia == 0:
            print("¡felicidades, adivinaste! :)")
            break
        elif diferencia <= 5:
            print("🔥 caliente!")
        elif diferencia <= 10:
            print("😐 tibio...")
        else:
            print("❄️ frío!")

    if input("¿quieres jugar de nuevo? (si/no): ").lower() != 'si':
        break