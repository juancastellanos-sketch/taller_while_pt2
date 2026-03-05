## inicio

# Programa donde un jefe quita vida al jugador

# 
# libraries
# 

import random

# 
# input
# 

vida = 50

# 
# processing
# 

while True:
    dano = random.randint(5, 20)
    vida = vida - dano
    
    print("El jefe te quitó:", dano)
    print("Vida restante:", vida)
    
    if vida <= 0:
        break

# 
# output
# 

print("Perdiste")


