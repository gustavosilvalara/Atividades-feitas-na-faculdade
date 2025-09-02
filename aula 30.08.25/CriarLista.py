
def SemRepetição(list, list2):
    for lista01 in lista1:
        for lista02 in lista2:
            if lista01 != lista02:
                lista1.append(lista02)
    return lista1

lista1 = ["pera", "uva", "maça", "uva"]
lista2 = ["pera", "uva", "maça", "uva","morango", "abacate"]

print(SemRepetição(lista1, lista2))
