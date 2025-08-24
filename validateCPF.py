class util:
    def validateCPF(self, cpf):
        v1 = [10,9,8,7,6,5,4,3,2]
        v2 = [11,10,9,8,7,6,5,4,3,2]

        cpf = cpf.strip() 
        cpf = cpf.replace(".", "") 
        cpf = cpf.replace("-", "")

        cpfsInvalidos = [
            '00000000000',
            '11111111111',
            '22222222222',
            '33333333333',
            '44444444444',
            '55555555555',
            '66666666666',
            '77777777777',
            '88888888888',
            '99999999999',
        ]

        if(len(cpf) != 11 or not cpf.isdigit() or cpf in cpfsInvalidos):
            return False

        CPF = cpf[0:9]
        soma = 0
        for i in range(0,9):
            soma += int(CPF[i]) * v1[i]
        
        resto = soma % 11

        if(resto < 2):
            resto = 0
        else:
            resto = 11 - resto
        
        CPF += str(resto)

        soma = 0
        for i in range(0,10):
            soma += int(CPF[i]) * v2[i]
        
        resto = soma % 11

        if(resto < 2):
            resto = 0
        else:
            resto = 11 - resto
        
        CPF += str(resto)

        if(CPF == cpf):
            return True
        
        return False
