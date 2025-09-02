def Media(list):
    alturas = 0.0       
    for altura in list:
        alturas += altura
    return alturas / len(list)

print("Digite a altura de pessoas")
print("Digite 0 caso queira parar")
listaDeAlturas = [] 
while(True):
    a = float(input("Digite aqui: "))
    if(a == 0):
        break
    else:
        listaDeAlturas.append(a)
    
res = Media(listaDeAlturas)
print(f"A média dessas alturas será {res:.2f}")