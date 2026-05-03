import time
print('----- Sistema de analise financeira -----')

def transacoes():
    transacoes = []
    while True:
        data = input('Digite a data: ')
        descricao = input('Descrição: ')
        valor = float(input('Digite o valor gasto: '))
        categoria = input('Digite a categoria: ')
        pagamento = input('Digite o tipo de pagamento: ')
        transacoes.append({'valor': valor, 'data': data, 'categoria': categoria, 'descricao': descricao, 'pagamento': pagamento})

        if input('Deseja inserir mais dados? (s/n): ').lower() != 's':
            break
    return transacoes

lista = transacoes()
print('----- Análise financeira concluída -----')
print('aqui estão os dados inseridos: ')
for transacao in lista:
    print(transacao["valor"])
    time.sleep(1)

print(lista)
