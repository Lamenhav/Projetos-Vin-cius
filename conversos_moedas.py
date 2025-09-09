while True:
    print('------ CONVERSOR DE MOEDAS ------')
    print('1. Real para Dolar.')
    print('2. Dolar para Real.')
    print('3. Real para Euro. ')
    print('4. Euro para Real. ')
    print('5. Sair.')

    escolha = int(input('Esolha uma das opções: '))

    if escolha == 1:
        valor_real = float(input('Digite o valor em REAL: '))
        cotacao_dolar = float(input('Digite o valor da cotação do DOLAR atual: '))
        total = valor_real / cotacao_dolar
        print(f'A conversão de Real para Dolar é: {total:.2f}')
    
    elif escolha == 2:
        valor_dolar = float(input('Digite o valor em DOLAR: '))
        cotacao_dolar = float(input('Digite o valor da cotação do DOLAR atual: '))
        total = valor_dolar * cotacao_dolar
        print(f'A conversao de DOLAR para REAIS é: {total:.2f}')

    elif escolha == 3:
        valor_real = float(input('Digite o valor em REAL: '))
        cotacao_euro = float(input('Digite o valor da cotação do EURO atual: ')) 
        total = valor_real / cotacao_euro
        print(f'O valor total da conversão de REAL para EURO é: {total:.2f}')

    elif escolha == 4:
        valor_euro = float(input('Digite o valor em EURO: '))
        cotacao_euro = float(input('Digite o valor da cotação do EURO atual: '))
        total = valor_euro * cotacao_euro
        print(f'O total da conversão de EURO para REAL é: {total:.2f}')

    elif escolha == 5:
        print('Fechando conversor, até mais!')
        break
