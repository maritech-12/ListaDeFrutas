# uma lista é uma "variavel" que suporta muitos dados

frutas = []
# quando eu coloco a lista apenas com [], eu estou dizendo que ela é vazia
print(frutas)


# o usuario pode adicionar valor a lista
# pode excluir a lista
# ver a lista
# sair da lista

print('----- bem vindo ao varejao Gen -----')
print('Suas opções são:')
print('1- add fruta')
print('2- excluir fruta')
print('3- ver lista')
print('4- sair')

escolha = int(input('Qual a opção desejada?'))
if escolha < 1 or escolha > 4:
    print('escolha nao reconhecida, finalizando o sistema')
else:
    while escolha >= 1 or escolha <= 4:
        # caso 1 - add
        if escolha == 1:
            nova_fruta = input('Qual fruta quer adicionar?')
            # para adicionar um elemento na lista
            # eu devo chamar a lista e dar o atributo append
            # anexando assim, o novo valor
            frutas.append(nova_fruta)
            print('Fruta' , frutas[-1] ,'adicionada')
            escolha = int(input('Qual a opção desejada?'))

        # caso 2- excluir
        elif escolha == 2:
            for posicao, cada_fruta in enumerate(frutas):
                print(posicao, " - ",cada_fruta)
            print('Agora voce pode excluir um produto')
            posicao_fruta = int(input('digite a posição da fruta'))
            frutas.pop(posicao_fruta - 1)
            # o comando pop é para excluir um item da 
            print('fruta excluida com sucesso')
            escolha = int(input('Qual a opção desejada?'))

            # caso 3 - ver lista
        elif escolha == 3:
            for nome_frutas in frutas:
                print(nome_frutas)
            escolha = int(input('Qual a opção desejada?'))
        # caso 4 - sair 
        elif escolha == 4:
            print('Tchau')
            break
                
        

             

