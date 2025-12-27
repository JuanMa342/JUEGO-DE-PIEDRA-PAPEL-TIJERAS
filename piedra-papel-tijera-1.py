jugador1 = input(" ¡Hola Jugador 1! ¿Qué eliges? ¿Piedra, papel ó tijera? : ")
jugador2 = input(" ¡Hola Jugador 2! ¿Qué eliges? ¿Piedra, papel ó tijera? : ")

if jugador1 == jugador2 :
    print(" ¡Ha sido un empate! ")
elif (jugador1 == "piedra" and jugador2 == "tijeras") or (jugador1 == "papel" and jugador2 == "piedra") or (jugador1 == "tijeras" and jugador2 == "papel") :
    print(" Ha ganado el jugador 1 ")
else :
    print(" Ha ganado el jugador 2 ")

