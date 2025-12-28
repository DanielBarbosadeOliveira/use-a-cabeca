def search4vowels(phrase:str) -> set:
    """Retornna vogais encontradas em uma palavra passada."""
    vowels = set('aeiou')
    return vowels.intersection(set(phrase))

print(search4vowels('caçamba azul'))


def search4letters(phrase: str, letters:str='aeiou') -> set:
    """Retorna um conjunto de 'letters' encontrados em 'phrase'."""
    return set(letters).intersection(set(phrase))


print(search4letters('brocolis e uma delicia', 'aoie'))
