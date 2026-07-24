#Programa para calcular el IMC 
peso = float(input("Peso (kg): ")) 
altura = float(input("Altura (M): "))
imc = peso / (altura ** 2)
print("El IMC es:", imc)
