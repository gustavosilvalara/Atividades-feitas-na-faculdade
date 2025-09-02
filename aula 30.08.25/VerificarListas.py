def Comparacao(list1, list2):
    newList = []
    for conteudo1 in list1:
        for conteudo2 in list2:
            if(conteudo1 == conteudo2):
                newList.append(conteudo1)
    return newList

lista1 = [1,2,3,4,5,6,7,8]
lista2 = [1,2,87]
res = Comparacao(lista1, lista2)

print(f"Os conteúdos que são iguais nas listas são {res}")