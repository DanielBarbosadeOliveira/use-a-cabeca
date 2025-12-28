vowels = {'a', 'e', 'e', 'i', 'o', 'u', 'u'}
print(vowels)

vowels2 = set('aeeiouu')
print(vowels2)
word = 'hello'

u = vowels.union(set(word))
print(u)


u_list = sorted(list(u))
print(u_list)

d =  vowels.difference(set(word))
print(sorted(list(d)))

i = vowels.intersection(set(word))
print(sorted(list(i)))

word = input("Digite alguma palavra: ")

found = vowels.intersection(set(word))

for i in found:
    print(i)
