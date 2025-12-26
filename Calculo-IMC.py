Nome= input("Digite seu nome: ")
print("*--------------------------------*")
print(f"Ola, {Nome} Seja Bem Vindo(a)!")
print("*--------------------------------*")
print("Este programa de calculo de IMC, ira te ajudar a saber se voce esta com o peso ideal.")
print("*--------------------------------*")
peso = float(input("Digite seu peso em kg: "))
altura = float(input("Digite sua altura em metros: "))
imc = peso / (altura ** 2)
print("Seu IMC e: {:.2f}".format(imc))
if imc < 18.5:
    print("Voce esta abaixo do peso ideal.")
elif 18.5 <= imc < 24.9:
    print("Voce esta com o peso ideal.")
elif 25 <= imc < 29.9:
    print("Voce esta com sobrepeso.")
elif 30 <= imc < 34.9:
    print("Voce esta com obesidade grau 1.")
elif 35 <= imc < 39.9:
    print("Voce esta com obesidade grau 2.")
else:
    print("Voce esta com obesidade grau 3.")
print("*--------------------------------*")
print("Obrigado por usar nosso programa!")
print("*--------------------------------*")
