lista = []
maior = 0
menor = 0

print('\033[0;35;41m')

for i in range(0, 2):
    lista.append(int(input(f'Digite um valor para posição {i}: ')))
    if i == 0:
        maior = menor = lista[i]
    else:
        if lista[i] > maior:
            maior = lista[i]
            if lista[i] < menor:
                menor = lista[i]

print('\033[0;33;45m')
print('-='*30)
print(f'Os valores digitados foram: {lista}')
print(f'O maior valor digitado foi {maior} na posição', end='')
for ind, num in enumerate(lista):
    if num == maior:
        print(f'{ind}...', end='')


print()
print(f'O menor valor digitado foi {menor} na posição', end='')
for ind, num in enumerate(lista):
    if num == menor:
        print(f'{ind}...', end='')

print()

