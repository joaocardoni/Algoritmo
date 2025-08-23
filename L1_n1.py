a=float(input("Diga o primeiro número:"))
b=float(input("Diga o segundo número:"))


def maior(a,b):
    if (a<b):
        return b
    elif (a>b):
         return a
    else:
        return "São Iguais"
  
resultado = maior(a,b)
print(f"O número {resultado} é o maior")


