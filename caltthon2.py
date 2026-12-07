while True:
    try:
        conta = input('Digite uma conta com as operações (+, -, /, *): ')
        conta = conta.replace(",", ".")

        if "+" in conta:
            partes = conta.split("+")
            if len(partes) != 2:
                print("Digite apenas uma operação por vez, ex.: 2+3")
                continue
            num1 = float(partes[0])
            num2 = float(partes[1])
            print(num1 + num2)
        elif "-" in conta:
            partes = conta.split("-")
            if len(partes) != 2:
                print("Digite apenas uma operação por vez, ex.: 2+3")
                continue
            num1 = float(partes[0])
            num2 = float(partes[1])
            print(num1 - num2)
        elif "/" in conta:
            partes = conta.split("/")
            if len(partes) != 2:
                print("Digite apenas uma operação por vez, ex.: 2+3")
                continue
            num1 = float(partes[0])
            num2 = float(partes[1])
            if num2 == 0:
                print("Não existe uma conta dividida por 0")
                continue
            else:
                print(num1 / num2)
        elif "*" in conta:
            partes = conta.split("*")
            if len(partes) != 2:
                print("Digite apenas uma operação por vez, ex.: 2+3")
                continue
            num1 = float(partes[0])
            num2 = float(partes[1])
            print(num1 * num2)
        else:
            print("Você não digitou um método de cálculo válido!")
            continue

    except ValueError:
        print("Para realizar a conta, você deve digitar um número!")
        continue
    
    continuar = input("Deseja fazer outra conta? (s/n): ")
    if continuar.lower() != "s":
        print("Até mais!")
        break

    

