todos = open('todos.txt', 'a')
print('Leve o lixo para fora', file=todos)
print('Lave a louça', file=todos)
print('Faça comida', file=todos)
todos.close()

with open('todos.txt') as tasks:
    for chore in tasks:
        print(chore, end='')
line = 'Café da manhã|almoço|Lanche da tarde|Jantar'
four_strings = line.split('|')
