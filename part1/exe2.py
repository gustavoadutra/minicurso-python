idade = input("Sua idade: ")
idade = int(idade)
if idade > 18:
    if (idade / 2 + 7) > 18:
        print("Idade minima do seu parceiro:", idade / 2 + 7)
    else:
        print("Idade minima do seu parceiro:", 18)
elif idade < 18:
    print("Apenas maiores de idade.")
