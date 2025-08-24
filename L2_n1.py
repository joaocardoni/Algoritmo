
def soma_codigo(n):
    soma = 0
    op = 0
    a=0
    for a in range(1, n+1):
        soma= soma + a
        op = op + 1
    l=[]
    l.append(soma)
    l.append(op)
    return l

def formula_soma_pa_raz1(n):
    soma=n*(n+1)/2
    return soma

n=int(input("Diga até qual número gostaria de somar"))
resultado_codigo = soma_codigo(n)
resultado_formula = formula_soma_pa_raz1(n)

print(f"Utilizando o código feito teremos uma soma igual a {resultado_codigo[0]} e um número total de operações iguais a {resultado_codigo[1]}\n já utilizando a fórmula teremos uma soma igual a {resultado_formula}")
