# CRIE UM PROGRAMA AONDE:
# O USUÁRIO POSSA DIGITAR CINCO VALORES NÚMERICOS
# CADASTRE-OS EM UMA **LISTA JÁ NA POSIÇÃO CORRETA DE INSERÇÃO(SEM USAR O SORT()) 
# NO TERMINAL SERÁ EXIBIDO 

lista = []

for c in range(0, 5):
    n = int(input('Digite o valor: '))
    if c == 0 or n > lista[-1]:
        lista.append(n)
        print('Valor adicionado ao final da lista')
    else:
        pos = 0
        while pos < len(lista):
            if n <= lista[pos]:
                lista.insert(pos, n)
                print(f'Valor {n} adicionado na posição {pos} da lista')
                break
            pos += 1

print('-='*30)
print(f'Os valores digitados em ordem é: {lista}')


