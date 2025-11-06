import random
import time

lista_pessoas = ["Gustavo", "Eduardo", "Ana", "Joao", "Maria", "Enzo"]


def lancar_dado():
    print("Sorteando...")
    time.sleep(4)
    return random.randint(0, 5)


resultado = lancar_dado()
print(lista_pessoas[resultado])
