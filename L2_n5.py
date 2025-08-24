def testecpf(cpf): 
    teste=cpf.isdigit()
    if teste ==True:
        lista_de_digitos = [int(digito) for digito in cpf]
    else:
        return 0
    if len(lista_de_digitos) != 11:
        return 0
    else:
        return 1


cpf = str(input("Digite o seu cpf:"))
resultado = testecpf(cpf)

if resultado == 1:
    print("CPF Válido")
else:
    print("CPF Inválido")