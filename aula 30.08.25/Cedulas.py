valor = int(input("Informe o valor que deverá ser pago: "))

cedula = 0
atual = 200
pagar = valor

while(True):
    if atual <= pagar : 
        pagar -= atual
        cedula += 1
    else:
        print(f"{cedula} cedula(s) de R$ {atual}")
        if pagar == 0:
            break
        if atual == 200:
            atual = 100
        elif atual == 100:
            atual = 50
        elif atual == 50:
            atual = 20
        elif atual == 20:
            atual = 10
        elif atual == 10:
            atual = 5
        elif atual == 5:
            atual = 2
        elif atual == 2:
            atual = 1
        elif atual == 1:
            atual = 0
        cedula = 0