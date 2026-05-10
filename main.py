from Conversores import ConversorDecimal, ConversorBinario, ConversorHexadecimal


def menu():
    print("--- CONVERSOR DE BASES ---")
    print("1. Decimal para Outros")
    print("2. Binário para Outros")
    print ("3. Hexadecimal para Outros")
    return input("Escolha uma opção: ")

def main():
    opcao = menu()
    valor = input("Digite o número: ")


    if opcao == '1':
        conversor = ConversorDecimal()
    elif opcao == '2':
        conversor = ConversorBinario()
    elif opcao == '3':
        conversor = ConversorHexadecimal()
    else:
        print("Opção inválida!")
        return


    resultado = conversor.converter(valor)
    print(f"\nResultado: {resultado}")

if __name__ == "__main__":
    main()