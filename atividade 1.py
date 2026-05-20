# EX1
# O usuário digitou "25" como sua idade em um formulário.
# Converta para inteiro e calcule a idade que ele terá daqui a 5 anos.
idade_str = "25"
idade_int = int(idade_str)
idade_futura = idade_int + 5
print("Idade daqui a 5 anos:", idade_futura)

# EX2
# Converta o número de ponto flutuante 7.999 para inteiro e observe o resultado.
num_float = 7.999
print("7.999 convertido para int:", int(num_float))

# EX3
# Converta a string "-3.14" para float e multiplique o resultado por 2.
num_str = "-3.14"
resultado_num = float(num_str) * 2
print("Resultado da multiplicação:", resultado_num)

# EX4
# Tente converter a string "cento e vinte" para inteiro e observe o que acontece.
int("cento e vinte")

# EX5
# Converta o número 42 para string e concatene com a palavra " respostas".
num_42 = 42
texto = str(num_42) + " respostas"
print("Resultado da concatenação:", texto)

# EX6
# Use a função complex() para criar um número complexo com parte real 3 e parte imaginária 5.
num_complexo = complex(3, 5)
print("Número complexo criado:", num_complexo)

# EX7
# Converta o número 0 para booleano e mostre o resultado.
print("0 convertido para bool:", bool(0))

# EX8
# Converta o número -100 para booleano e mostre o resultado.
print("-100 convertido para bool:", bool(-100))

# EX9
# Converta o número 3.1415 para inteiro e depois para string, tudo em uma única linha.
resultado_linha_unica = str(int(3.1415))
print("Resultado em uma linha:", resultado_linha_unica)

# EX10
# Some um número inteiro (5) com um float (2.3) e verifique qual é o tipo do resultado.
soma = 5 + 2.3
print("Resultado da soma:", soma)
print("Tipo do resultado:", type(soma))
