# 📜 Descrição do Código

Este código em Python solicita o nome e a média final de um aluno, e informa se ele foi aprovado, está de recuperação ou reprovado.

## 🚀 Como funciona
1. O programa pede ao usuário:
   - Nome do aluno (`input` como string)
   - Média final (`input` convertido para `float`)
2. Usa uma estrutura condicional (`if`, `elif`, `else`) para verificar:
   - **Média maior ou igual a 7** → "Aprovado" com mensagem de parabéns 🎉
   - **Média entre 5 e 6,99** → "Recuperação" com incentivo para estudar 📚
   - **Média menor que 5** → "Reprovado" com mensagem de incentivo para tentar novamente 😡
3. Exibe o resultado com o nome do aluno na mensagem.

## 📌 Código
```python
nome = input("Digite o nome do aluno: ")
media = float(input("Digite a média do aluno: "))

if media >= 7:
    print(f"{nome}, você está aprovado! Parabéns!🎉")
elif media >= 5:
    print(f"{nome}, você está de recuperação. Estude mais.📚")
else:
    print(f"{nome}, você está reprovado! Infelizmente, tente novamente.😡")
```

## 🖥️ Exemplo de uso
**Entrada:**
```
Digite o nome do aluno: João
Digite a média do aluno: 6.5
```

**Saída:**
```
João, você está de recuperação. Estude mais.📚
```

## 🛠️ Observações
- A média é convertida para `float` para permitir valores com casas decimais.
- A ordem das condições garante que apenas uma mensagem será exibida.
- Os emojis nas mensagens são opcionais, mas deixam a saída mais divertida.
