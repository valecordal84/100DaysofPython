print ("Esto es una calculadora de propinas")

recibo = int(input("Cuanto es el total del recibo? "))
propina = int(input("Cuanta propina desean dejar? (en porcentaje) "))
propina_a_sumar = (propina / 100) + 1
total = recibo * propina_a_sumar
personas = int(input("Entre cuantas personas van a dividir la cuenta? "))
division = total / personas
print (f"Cada persona deberá pagar ${division}")
