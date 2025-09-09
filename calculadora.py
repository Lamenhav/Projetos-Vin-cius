
while True:
    print('------ CALCULADORA ------')
    print('1. Adicao')
    print('2. Subtracao')
    print('3. Multiplicacao')
    print('4. Divisao')
    print('5. Sair')

    escolha = int(input('Qual operação deseja fazer, Digite 1-5:'))

    if escolha == 1:
            numeros = []
            while True:
                entrada = input('Digite os numeros para operação ou digite "fim" para realizar a operação: ')
                if entrada == 'fim':
                    break
                numeros.append(float(entrada))
                if len(numeros) > 0:
                    soma = sum(numeros)
            print(f'A soma dos números é: {soma}.')

    elif escolha == 2:
        numeros = []
        while True:
            entrada = input('Digite os numeros para operação ou digite "fim" para realizar a operação: ')
            if entrada == 'fim':
                break
            else:
                 numeros.append(float(entrada))
        if len(numeros) > 0:
            resultado_subtração = numeros[0]
            for numero in numeros[1: ]:
                resultado_subtração -= numero
            print(f'O resultado da subtração é: {resultado_subtração} ')

    elif escolha == 3:
        numeros = []
        while True:
            entrada = input('Digite os numeros para operação ou digite "fim" para realizar a operação: ')
            if entrada == 'fim':
                break
            else:
                numeros.append(float(entrada))
        if len(numeros) > 0:
            resultado_multiplicacao = numeros[0]
            for numero in numeros[1: ]:
                resultado_multiplicacao *= numero
            print(f'O resultado da multiplicação é: {resultado_multiplicacao} ')

    elif escolha == 4:
        numeros = []
        while True:
            entrada = input('Digite os numeros para operação ou digite "fim" para realizar a operação: ')
            if entrada == 'fim':
                break
            else:
                numeros.append(float(entrada))
        if len(numeros) > 0:
            resultado_divisao = numeros[0]
            for numero in numeros [1: ]:
                resultado_divisao /= numero
            print(f'O resultado da divisão é: {resultado_divisao}')
    
    elif escolha == 5:
        print('Fechando Calculadora, ate mais!')
        break