senha_correta = str("senha123")

def teste_senha(senha_correta):
    a=1
    while a<=3:
        senha_digitada = str(input("Digite a senha:"))
        if senha_digitada == senha_correta:
            a=4
            return 1
        else:
            a=a+1

resultado=teste_senha(senha_correta)

if resultado ==1:
    print("Bem-vindo")
else:
    print("Acesso negado")