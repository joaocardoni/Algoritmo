#3. Crie uma função que verifique se um número é primo.
#Ler um número
#Verificar se é primo

def primabilidade(num):

    var=0
    primabilidade=1
    for var in range (2,num):
        if (num%var)==0:
            primabilidade=0
        
    if primabilidade ==0:
        return 0
    else:
        return 1
    
num=int(input("Digite o número que gostaria de saber se é primo:"))

resultado=primabilidade(num)

if resultado ==0:
    print("O número não é primo")
else:
    print("O número é primo")