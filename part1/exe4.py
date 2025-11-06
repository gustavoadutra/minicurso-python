pessoas_lista = ["Gustavo", "Ana", "Joao", "Eduardo"]

nome = input("Nome: ")
idade = int(input("Idade: "))

if idade >= 18:
    pessoas_lista.append(nome)
    print(nome, "adicionado")
