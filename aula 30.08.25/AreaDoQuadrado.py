def AreaQuadrado (lado):
    return lado ** 2

ladoInformado = -1
while(True):
    print("Digite 0 caso queira sair da operação")
    ladoInformado = int(input(("Informe um lado do quadrado: ")))
    if(ladoInformado == 0):
        break
    else:
        res = AreaQuadrado(ladoInformado)
        print(f"\nA área do quadrado é {res}\n")
