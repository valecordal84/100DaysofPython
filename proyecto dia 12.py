import random

print("Bienvenido al juego de adivinar el número secreto")
print("Estoy pensando en un número entre 1 y 100")
dificultad = input("Elige una dificultad (fácil, difícil): ").lower()

if dificultad == "facil":
    intentos = 10
elif dificultad == "dificil":
    intentos = 5

numero_secreto = random.randint(1, 100)
while intentos > 0:
    
    
    adivino = int(input("Adivina el número: "))
    if adivino < numero_secreto:
        print("El número es mayor")
    elif adivino > numero_secreto:
        print("El número es menor")
    else:
        print("¡Felicidades! Has adivinado el número secreto")
        break
    intentos -= 1
    print(f"Te quedan {intentos} intentos")
    
if intentos == 0:
    print(f"Lo siento, has perdido. El número secreto era {numero_secreto}")
print("Gracias por jugar")

