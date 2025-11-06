lista_num = [1, 2, 3, 4, 5, 6]

soma_final = 0

for num in lista_num:
    if num % 2 != 0:
        print("Impar: ", num)
        soma_final = soma_final + num

print("Soma final", soma_final)
