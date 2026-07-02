# Solicita um número inteiro ao usuário
numero = int(input("Digite um número: "))

# Calcula o dobro
dobro = numero * 2

# Exibe o resultado
print(f"Dobro: {dobro}")

# Lê a idade da pessoa
idade = int(input("Digite a idade: "))

# Verifica se é maior ou menor de idade
if idade >= 18:
    print("Maior de idade")
else:
    print("Menor de idade")

    # Recebe as duas notas do aluno (usando float para permitir números com vírgula)
nota1 = float(input("Nota 1: "))
nota2 = float(input("Nota 2: "))

# Calcula a média aritmética
media = (nota1 + nota2) / 2

# Apresenta o resultado
print(f"Média: {media}")

# Estrutura de repetição de 1 até 11 (o stop é exclusivo, então para no 10)
for i in range(1, 11):
    print(i)

    # Solicita os dois números ao usuário
num1 = float(input("Número 1: "))
num2 = float(input("Número 2: "))

# Realiza os cálculos
soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2

# Tratamento para evitar divisão por zero
if num2 != 0:
    divisao = num1 / num2
else:
    divisao = "Não é possível dividir por zero"

# Apresenta todos os resultados
print(f"\nSoma: {soma}")
print(f"Subtração: {subtracao}")
print(f"Multiplicação: {multiplicacao}")
print(f"Divisão: {divisao}")