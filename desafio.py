import time
from random import randint

lista = []
jogos = []
cont = []

print('\033[35;1m]')

print('-='*8, 'Jogo mega sena', '-='*8)
print()

quant = int(input('Quantos jogos você deseja fazer? '))
total = 1

while total <= quant:
    cont = 0
    while True:
        num = randint(1, 60)
        if num not in lista:
            lista.append(num)
            cont += 1
        if cont >= 6:
            break
    lista.sort()
    jogos.append(lista[:])
    lista.clear()
    total += 1

print('-='*6, f'Sorteando {quant} jogos', '-='*6)

for i, n in enumerate(jogos):
    time.sleep(1)
    print(f'{i+1} e jogo: {n}') 
time.sleep(i)
print('-='*6, 'Boa Sorte', '-='*6)