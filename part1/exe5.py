pessoas_lista = ["Gustavo", "Ana", "Joao", "Eduardo"]

nome = input("Nome: ")
idade = int(input("Idade: "))

if idade >= 18:
    pessoas_lista.append(nome)
    print(nome, "adicionado")

print("Primeira pessoa:", pessoas_lista[0])

pessoas_lista[0] = "Carlos"

print("Primeira pessoa atualizada:", pessoas_lista[0])

print("Ultima pessoa da lista:", pessoas_lista[-1])
