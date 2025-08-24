from validateCPF import util

def main():
    util_instance = util()

    cpf = input('Informe seu CPF: ')
    if util_instance.validateCPF(cpf):
        print("CPF válido")
    else:
        print("CPF inválido")

if __name__ == "__main__":
    main()
