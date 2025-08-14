nome = input("Digite o nome do aluno: ")
media = float(input("Digite a média do aluno: "))

if media >= 7:
    print(f"{nome}, você está aprovado! Parabéns!🎉")
elif media >= 5:
    print(f"{nome}, você está de recuperação. Estude mais.📚")
else:
    print(f"{nome}, você está reprovado! Infelizmente, tente novamente.😡")