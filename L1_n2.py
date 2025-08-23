def tabuada(n,t):
    a=0

    for a in range(0,(t+1)):
        c=n*a
        print(c)
n=float(input("Diga qual o número deve-se calculada a tabuada:"))
t=int(input("Diga até qual número gostaria de calcular a tabuada:"))

resultado=tabuada(n,t)