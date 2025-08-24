def maior_menor_media(quant):
    lista_notas=[]
    a=1
    menor_nota=100
    maior_nota=0
    lista_resultado=[]
    while a<= quant:
        n=float(input(f"Diga a {a}° nota:"))
        lista_notas.append(n)
        a=a+1
        if n<menor_nota:
            menor_nota=n
        if n>maior_nota:
            maior_nota=n
    k=0 #somatorio
    b=0 #variavel para utilizar o while
    while b <(quant):
        k=k+(lista_notas[b-1])
        b=b+1
    media=k/quant
    lista_resultado.append(menor_nota)
    lista_resultado.append(maior_nota)
    lista_resultado.append(media)
    return lista_resultado

quant=int(input("Diga quantos são os alunos da turma (apenas número):"))

resultado= maior_menor_media(quant)

media=resultado[2]
maior_nota=resultado[1]
menor_nota=resultado[0]

print(f"A média das notas da turma será igual a {media}, a maior nota será {maior_nota} e a menor nota será {menor_nota}")