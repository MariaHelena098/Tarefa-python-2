#Descubrindo se número é negativo ou positivo:

número = int(input("Digite um número: "))
if número > 0 : 
    print("Número é positivo")
else:
        print("Número é negativo")

#Dobro de um número:

número = int(input("Digite um número: "))
resultado = número * número
print (resultado)

#Mostrando o tipo da variável:

váriavel = type(input("Digite váriavel: "))
print (váriavel)

#Descobrindo se o número é par ou ímpar:

número = int(input("Digite um número: "))
if número % 2 == 0:
    print ("Número é par")
else:
    print("Número é ímpar")

#O triplo de um número:

número = int(input("Digite um número: "))
resultado = número * 3
print(resultado)

#Descobrindo qual dos dois números é o maior:

primeiro_número = int(input("Digite primeiro número: "))
segundo_número = int(input("Digite o segundo número: "))
if primeiro_número < segundo_número:
    print("Segundo número é maior")
else:
    print("Primeiro número é maior")

#Descobrindo se o número é maior ou menor que 10:

valor = int(input("Digite um número: "))
if valor < 10:
    print("Número é menor que 10")
else:
    print("Número é maior que 10")

#Se número for positivo mostrar sua raiz aproximada:

valor = int(input("Digite um número: "))
if valor > 0:
   resultado = valor ** 0.5
   print(resultado)
else:
    print("Número inválido")

#Mostrando a metade de um número:

valor = float(input("Digite um número: "))
resultado = valor / 2
print (resultado)

#Descobrindo se número está dentro do intervalo entre 0 e 10:

valor = int(input("Digite um número: "))
if valor >= 0 and valor <= 10:
    print("Dentro do intervalo")
else:
    print("Fora do intervalo")

#Descobrindo se número é par positivo, par negativo ou ímpar:

valor = int(input("Digite um número:"))
if valor % 2 == 0 and valor > 0 :
    print("Par positivo")
elif valor % 2 == 0 and valor < 0 :
    print("Par negativo")
else:
    print("Ímpar")

#Mostrando a soma de dois números, descobrindo qual é maior ou se são iguais:

primeiro_número =  int(input("Digite o primeiro número: "))
segundo_número = int(input("Digite o segundo número: "))
resultado = primeiro_número + segundo_número
print(resultado)
if primeiro_número > segundo_número:
    print("Primeiro número é maior")
elif primeiro_número < segundo_número:
    print ("Segundo número é maior")
else:
    print("Números são iguais")

#Se número for maior que 100 mostre a metade, senão mostre o dobro:

valor = int(input("Digite um número: "))
if valor > 100:
   resultado = valor / 2 
   print (resultado)
else: 
    resultado = valor * 2
    print(resultado)

#Descobrindo se número é múltiplo de 3:

valor = int(input("Digite um número: "))
if valor % 3 == 0:
    print("Múltiplo de 3")
else:
    print("Não múltiplo")

#Descobrindo se número está entre 10 e 20:

valor = int(input("Digite um número: "))
if valor <=10 or valor <=20:
    print("Dentro")
else:
    print("Fora")

#Mostrando tipo da variável:

variável = input("Digite uma variável: ")
print (type(variável))
if variável is int:
    resultado = int **2
    print(resultado)

#Leitura e classificação de idades:

idade = int(input("Digite uma idade: "))
if idade < 18:
    print("Menor de idade")
elif idade >= 18 and idade <= 59:
    print("Adulto")
else: 
    print("Idoso")

#Descobrindo se número é par positivo, par negativo, ímpar positivo, ímpar negativo ou neutro:

valor = int(input("Digite um número: "))
if valor % 2 == 0 and valor > 0:
    print("Número é par e positivo") 
elif valor % 2 == 0 and valor < 0:
    print ("Número é par e negativo")
elif valor % 2 != 0 and valor > 0:
    print ("Número é ímpar e positivo")
elif valor % 2 != 0 == False and valor < 0:
    print ("Número é ímpar e negativo")
else:
    print ("Número é neutro")

#Descobrindo se os números são iguais ou diferentes:

primeiro_valor = int(input("Digite primeiro número: "))
segundo_valor = int(input("Digite o segundo número: "))
if primeiro_valor == segundo_valor:
    print("Os dois números são iguais")
else:
    resultado = primeiro_valor - segundo_valor
    print (resultado)

#Descobrindo se número está dentro do intervalo:

valor = int(input("Digite um número: "))
if valor >= 0 and valor <= 100:
    print("Está dentro do intervalo")
else:
    print(valor)


