import random


tiposAposta = ["unica", "dupla", "rua", "six", "coluna", "duzia", "parimpar"]
multiplicadores = [35, 17, 11, 5, 2, 2, 1]

# Função para verificar se o número é válido
def numeroValido(numero):
    if numero >= 1 and numero <= 36:
        return True
    else:
        return False

# Função para gerar uma dúzia
def gerarDuzia(inicio):
    if inicio == 1:
        return list(range(1, 13))
    elif inicio == 13:
        return list(range(13, 25))
    elif inicio == 25:
        return list(range(25, 37))
    else:
        return []

# Função principal
def main():
    print("=== SIMULADOR DE ROLETA SIMPLIFICADO ===")
    print("Regra: se sair 0, a banca ganha tudo.\n")

    valores = []
    tipos = []
    dados = []

    # Coleta de apostas de 3 jogadores
    for i in range(3):
        print(f"\n--- Jogador {i + 1} ---")
        print(f"Tipos de aposta disponíveis: {tiposAposta}")
        tipo = input("Escolha o tipo de aposta: ")

        if tipo not in tiposAposta:
            print("Tipo inválido! Tente novamente.")
            tipo = input("Escolha o tipo de aposta: ")

        valor = float(input("Valor da aposta (R$): "))

        # Captura dos dados da aposta
        if tipo == "unica":
            numero = int(input("Número (1 a 36): "))
            dados.append([numero])
        elif tipo == "dupla":
            a = int(input("Primeiro número: "))
            b = int(input("Segundo número: "))
            dados.append([a, b])
        elif tipo == "rua":
            inicio = int(input("Início da rua (1,4,7,...,34): "))
            dados.append([inicio, inicio + 1, inicio + 2])
        elif tipo == "six":
            inicio = int(input("Início do six (1,7,13,19,25,31): "))
            dados.append([inicio, inicio + 1, inicio + 2, inicio + 3, inicio + 4, inicio + 5])
        elif tipo == "coluna":
            coluna = int(input("Digite 1, 2 ou 3 para escolher a coluna: "))
            colunaNums = []
            num = coluna
            while num <= 36:
                colunaNums.append(num)
                num += 3
            dados.append(colunaNums)
        elif tipo == "duzia":
            inicio = int(input("Início da dúzia (1, 13, 25): "))
            dados.append(gerarDuzia(inicio))
        elif tipo == "parimpar":
            escolha = input("Digite 'par' ou 'impar': ")
            dados.append([escolha])
        else:
            dados.append([])

        tipos.append(tipo)
        valores.append(valor)

    # Sorteio automático da roleta
    numeroSorteado = random.randint(0, 36)
    print(f"\n Número sorteado: {numeroSorteado}")

    pagamentos = [0, 0, 0]
    totalApostado = 0

    # Verificação das apostas
    for i in range(3):
        totalApostado += valores[i]
        tipo = tipos[i]
        info = dados[i]

        if numeroSorteado == 0:
            pagamentos[i] = 0
        else:
            if tipo == "unica" and numeroSorteado == info[0]:
                pagamentos[i] = valores[i] * 35
            elif tipo == "dupla" and numeroSorteado in info:
                pagamentos[i] = valores[i] * 17
            elif tipo == "rua" and numeroSorteado in info:
                pagamentos[i] = valores[i] * 11
            elif tipo == "six" and numeroSorteado in info:
                pagamentos[i] = valores[i] * 5
            elif tipo == "coluna" and numeroSorteado in info:
                pagamentos[i] = valores[i] * 2
            elif tipo == "duzia" and numeroSorteado in info:
                pagamentos[i] = valores[i] * 2
            elif tipo == "parimpar":
                if info[0] == "par" and numeroSorteado % 2 == 0:
                    pagamentos[i] = valores[i] * 1
                elif info[0] == "impar" and numeroSorteado % 2 == 1:
                    pagamentos[i] = valores[i] * 1


    print("\n=== RESULTADOS ===")
    for i in range(3):
        print(f"Jogador {i + 1} → Tipo: {tipos[i]} | Valor: R${valores[i]:.2f} | Pagamento: R${pagamentos[i]:.2f}")

    bancaLiquida = totalApostado - sum(pagamentos)
    print(f"\n Ganho líquido da banca: R${bancaLiquida:.2f}")

    if numeroSorteado == 0:
        print("Regra aplicada: saiu 0 → banca ganha tudo!")


main()
