def Verificacao(palavraInformado, lista):
    for string in lista:
        if(string == palavraInformado):
            return "A palavra está na lista"
        else:
            return "Não esta na lista"
        
        
listaPadrão = {"Maça", "Laranja", "Morango"}

palavra = input("Digite uma fruta: ")
print(Verificacao(palavra, listaPadrão))