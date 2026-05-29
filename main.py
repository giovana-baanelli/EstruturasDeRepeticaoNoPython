#1
n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))

if n1 > n2:
    print("O maior número é:", n1)
else:
    print("O maior número é:", n2)

#2
valor = float(input("Digite um valor: "))

if valor >= 0:
    print("Valor positivo")
else:
    print("Valor negativo")

#3
letra = input("Digite F ou M: ").upper()

if letra == "F":
    print("Feminino")
elif letra == "M":
    print("Masculino")
else:
    print("Sexo inválido")

#4
letra = input("Digite uma letra: ").lower()

if letra in ['a','e','i','o','u']:
    print("Vogal")
else:
    print("Consoante")

#5
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = (nota1 + nota2) / 2

if media == 10:
    print("Aprovado com Distinção")
elif media >= 7:
    print("Aprovado")
else:
    print("Reprovado")

#6
p1 = float(input("Preço do produto 1: "))
p2 = float(input("Preço do produto 2: "))
p3 = float(input("Preço do produto 3: "))

menor = min(p1, p2, p3)

print("Você deve comprar o produto que custa:", menor)

#7
turno = input("Digite M (Matutino), V (Vespertino) ou N (Noturno): ").upper()

if turno == "M":
    print("Bom Dia!")
elif turno == "V":
    print("Boa Tarde!")
elif turno == "N":
    print("Boa Noite!")
else:
    print("Valor inválido!")

#8
salario = float(input("Digite o salário: "))

if salario <= 280:
    percentual = 20
elif salario <= 700:
    percentual = 15
elif salario <= 1500:
    percentual = 10
else:
    percentual = 5

aumento = salario * percentual / 100
novo_salario = salario + aumento

print("Salário antes:", salario)
print("Percentual de aumento:", percentual, "%")
print("Valor do aumento:", aumento)
print("Novo salário:", novo_salario)

#9
dia = int(input("Digite um número (1 a 7): "))

dias = {
    1: "Domingo",
    2: "Segunda",
    3: "Terça",
    4: "Quarta",
    5: "Quinta",
    6: "Sexta",
    7: "Sábado"
}

if dia in dias:
    print(dias[dia])
else:
    print("Valor inválido")

#10
nota1 = float(input("Nota 1: "))
nota2 = float(input("Nota 2: "))

media = (nota1 + nota2) / 2

if media >= 9:
    conceito = "A"
elif media >= 7.5:
    conceito = "B"
elif media >= 6:
    conceito = "C"
elif media >= 4:
    conceito = "D"
else:
    conceito = "E"

print("Notas:", nota1, nota2)
print("Média:", media)
print("Conceito:", conceito)

if conceito in ["A","B","C"]:
    print("APROVADO")
else:
    print("REPROVADO")

#11
import math

a = float(input("Digite A: "))

if a == 0:
    print("Não é equação do segundo grau")
else:
    b = float(input("Digite B: "))
    c = float(input("Digite C: "))

    delta = b**2 - 4*a*c

    if delta < 0:
        print("Não possui raízes reais")
    elif delta == 0:
        x = -b / (2*a)
        print("Uma raiz:", x)
    else:
        x1 = (-b + math.sqrt(delta)) / (2*a)
        x2 = (-b - math.sqrt(delta)) / (2*a)

        print("Duas raízes:", x1, "e", x2)

#12
pontos = 0

respostas = [
    "Telefonou para a vítima?",
    "Esteve no local do crime?",
    "Mora perto da vítima?",
    "Devia para a vítima?",
    "Já trabalhou com a vítima?"
]

for pergunta in respostas:
    r = input(pergunta + " (S/N): ")
    if == "S":
        pontos += 1

if pontos == 2:
    print("Suspeita")
elif 3 <= pontos <= 4:
    print("Cúmplice")
elif pontos == 5:
    print("Assassino")
else:
    print("Inocente")