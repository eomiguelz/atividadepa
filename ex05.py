################################################################
# Descrição:             Calcula o quociente inteiro de uma    #
#                        divisão usando subtrações em laço.    #
# Parâmetros de entrada: Dividendo e divisor (números          #
#                        inteiros).                            #
# Valores de saída:      Quantas vezes o divisor cabe no       #
#                        dividendo.                            #
# Autor:                 Seu Nome Completo                     #
################################################################


def le_inteiro(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Valor inválido. Digite um número inteiro.")


dividendo = le_inteiro("Dividendo: ")
divisor = le_inteiro("Divisor: ")

if divisor == 0:
    print("Não é possível dividir por zero.")
else:
    # trabalha com valores absolutos e ajusta o sinal no final
    resto = dividendo if dividendo >= 0 else -dividendo
    passo = divisor if divisor >= 0 else -divisor
    quociente = 0

    while resto >= passo:
        resto = resto - passo
        quociente = quociente + 1

    if (dividendo < 0) != (divisor < 0):
        quociente = -quociente

    print(f"O divisor cabe {quociente} vez(es) no dividendo.")
    print(f"Quociente inteiro: {quociente}")
