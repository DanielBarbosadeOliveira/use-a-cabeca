prices = []

temps = [32.0, 212.0, 0.0, 81.6, 100.0, 45.3]

temps.sort()
# Ordena os objetos da lista temps em ordem crescente
# ou decrescente se colocar o parâmetro reverse=True.
print(temps)

words = ['hello', 'world']

car_details = ['Toyota', 'RAV4', 2.2, 60807]

everything = [prices, temps, words, car_details]

odds_and_end = [[1, 2, 3], ['a', 'b', 'c'], ['one', 'two', 'tree']]

vowels = ['a', 'e', 'i', 'o', 'u']
word = input("Provide a word to search for vowels: ")
found = []

for letter in word:
    if letter in vowels:
        if letter not in found:
            found.append(letter)
for vowel in found:
    print(vowel)

if len(found) < 1:
    print('Nenhuma vogal encontrada')

# Métodos para remoção de objetos

# Remove: Tem o valor de um objeto como seu único argumento
# , remove a primeira ocorrencia de um dado.
# Se o obeto não estiver na lista, gerará um erro
nums = [1, 2, 3]
nums.remove(1)
print(nums)
# pop: remove e retorna o último valor caso não seja informado
# algum valor no parâmetro
# ou caso informe algum valor de indice será removido
# e retornado o objeto do indice informado.
nums.pop()  # Retirou o número
print(nums)
nums.pop(0)
print(nums)

# Estender uma lista
# extend: tem uma lista de objetos como seu único argumento:
# O método tem uma segunda lista e adiciona cada um de seus objetos
# a uma lista existente.
# Esse método é útil para combinar duas listas em uma:
nums.extend([3, 4])
print(nums)

# insert: tem um valo de indice e um objeto como seus argumentos: o método
# insere um objeto em uma lista existente antes de um valor
# de índice específico.
nums.insert(0, 1)
# Primeiro argumento é o indice do objeto a inserir antes
# , o segundo argumento é o valor a inserir
print(nums)

# Copiar listas
# Se usar um operador de atribuição para pegar os dados de uma lista
# para uma nova variável,
# você não estará copiando os valores e sim apontando essa nova variável
# para os mesmos valores da lista.
# EX:
first = [1, 2, 3, 4, 5]
second = first
# second não pegou uma cópia dos dados de first, na verdade,
# second está apontando para o mesmo espaço de memória do first
# método copy()
third = second.copy()
# Agora sim foi feito uma cópia

# Notação ded colchetes
saying = "Don't panic!"
letters = list(saying)
print(letters[0])
# Retorna o primeiro objeto da lista
print(letters[-1])
# retorna o último item da lista
# Podemos usar star, stop e step nas lista, como o exemplo abaixo:
print(letter[0:10:3])


# Melhorando a ranformalão de don't panic em on tap
phrase = "Don't panic"
plist = list(phrase)
new_phrase = ''.join(plist[1:3])
new_phrase = new_phrase + ''.join([plist[5], plist[4], plist[7], plist[6]])
print(new_phrase)

# Imprimir itens na lista como string, separadas por uma vírgula
list2 = ["bye", "hallo", "hola", "olá"]
print(",".join(list2))
a, b, c, d = list2.copy()
print(a)

