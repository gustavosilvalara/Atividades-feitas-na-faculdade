def Maximo(x, y):
    if(x > y):
        return x
    else:
        return y
num1 = -1
while(True):
    num1 = int(input("Digite o primeiro número: "))
    if num1 == 0:
        break
    else:
        num2 = int(input("Digite o segundo número: "))

        result = Maximo(num1, num2)
        print(f"O maior valor entre {num1} e {num2} é {result}")