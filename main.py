print('----- Sistema de analise financeira -----')

def inserir_dados():
    global valor, data, categoria
    lista_gastos = {"valor": [], "data": [], "categoria": []}
    while True:
        valor = input('Digite o valor gasto: ')
        if valor not in '':
            lista_gastos['valor'].append(float(valor))
        data = input('Digite a data: ')
        if data not in '':
            lista_gastos['data'].append(data)
        categoria = input('Digite a categoria: ')
        if categoria not in '':
            lista_gastos['categoria'].append(categoria)
        continuar = input('Deseja inserir mais dados? (s/n): ')
        if continuar.lower() != 's':
            break
    return lista_gastos

lista = inserir_dados()
print('----- Análise financeira concluída -----')
print('aqui estão os dados inseridos: ')
print(lista)