import random
print("Bienvenido al juego de 'higher or lower'!")

datos = {
    "Cristiano Ronaldo": 666, "Messi": 507, "Mbappe": 127, "Neymar": 231, "Haaland": 38
}

def reglas():
    print("Reglas del juego:")
    print("1. Se te mostrará una persona con su cantidad de seguidores en Instagram (en millones).")
    print("2. Debes adivinar si la siguiente persona tiene más o menos seguidores.")
    print("3. Si aciertas, ganas un punto y continúas jugando.")
    print("4. Si fallas, el juego termina y se muestra tu puntuación final.")
    print("¡Buena suerte!")
    
def jugar():
    puntuacion = 0
    persona1, seguidores1 = random.choice(list(datos.items()))
    continuar = True
    while continuar == True:
        print(f"Puntuación actual: {puntuacion}")
        persona2, seguidores2 = random.choice(list(datos.items()))
        while persona1 == persona2:
            persona2, seguidores2 = random.choice(list(datos.items()))
        print(f"\nPersona 1: {persona1} con {seguidores1} millones de seguidores.")
        eleccion = input(f"¿Tiene {persona2} más o menos seguidores que {persona1}? (escribe 'mas' o 'menos'): ").strip().lower()
        if (eleccion == "mas" and seguidores2 > seguidores1) or (eleccion == "menos" and seguidores2 < seguidores1):
            puntuacion += 1
            print(f"¡Correcto! {persona2} tiene {seguidores2} millones de seguidores.")
        else:
            print(f"¡Incorrecto! {persona2} tiene {seguidores2} millones de seguidores.")
            print(f"Tu puntuación final es: {puntuacion}")
            continuar = False
        persona1, seguidores1 = persona2, seguidores2

while True:
    menu = input("¿Quieres jugar o leer las reglas? (J / R / otro boton para salir): ").strip().upper()
    if menu == "R":
        reglas()
    elif menu == "J":
        jugar()
    else:
        print("Gracias por jugar. ¡Hasta luego!")
        break