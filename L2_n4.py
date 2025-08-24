def name_search(quantidade, lista_nome, nome_procurado):


  b=0
  while b<(len(lista_nome)):
    if lista_nome[b]==nome_procurado:
      return (b+1)
      b=len(lista_nome)
    elif b==(len(lista_nome)-1):
      return None
      b=b+1
    else:
      b=b+1

quantidade=int(input("Diga quantos nomes há na lista (apenas número):"))

lista_nome =[]
a=0
while a<(quantidade):
  novo=str(input("Diga o nome do aluno para inserir na lista(em letra minúscula)"))
  lista_nome.append(novo)
  a=a+1

nome_procurado=str(input("Digite qual é o nome buscado (todo em letra minúscula)"))

resultado = name_search(quantidade, lista_nome, nome_procurado)
if resultado == None:
  print("Nome não encontrado")
else:
  print(f"O nome está na posição {resultado}")





