from ast import While


nombre1 = input("como se llama el jugador 1 ? ")
nombre2 = input("como se llama el jugador 2 ? ")

partidas = 0

while partidas < 3:
     print(f"\n--- ronda {partidas + 1} ---")
     jugador1 = input("Hola jugador1 que eliges? piedra, papel o tieras?: ").lower()
     jugador2 = input("Hola jugador2 que eliges? piedra, papel o tieras?: ").lower()

     condicion1 = jugador1 == "piedra" and jugador2 == "tieras"
     condicion2 = jugador1 == "papel" and jugador2 == "piedra"
     condicion3 = jugador1 == "tieras" and jugador2 == "papel"

     if jugador1 == jugador2:
         print("Ha sido un empate")
     elif condicion1 or condicion2 or condicion3:
         print('ha Ganado:', nombre1)
     else:
         print('ha Ganado:', nombre2)
     
     partidas +=1
print("\nfin del juego")

     