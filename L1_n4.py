
def lista(tam):
    a=0
    l=[]
    for a in range(0,tam):
        a=float(input("Diga o número da lista:"))
        l.append(a)
    return l

def media_lista(l):
    soma=0
    for b in range(len(l)):
        soma=soma+l[b]
    media=soma/len(l)
    return media




tam=int(input("Diga quantos números há na lista:"))
crialista= lista(tam)
resultado = media_lista(crialista)
print(f"A média dos números é {resultado}")

