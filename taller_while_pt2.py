## inicio

# Juego de adivinar el número

# 
# libraries
# 

import random

# 
# input
# 

numero = random.randint(1, 100)
intento = 0

# 
# processing
# 

while intento != numero:
    intento = int(input("Adivina el número (1-100): "))
    
    if intento < numero:
        print("Más alto")
    elif intento > numero:
        print("Más bajo")

# 
# output
# 

print("¡Correcto! Adivinaste el número")