from pokemons import *

def escolher_pokemon(pokemons,nome,escolha_bloqueada =None):
    
    while True:
        for i in range(len(pokemons)):
            print(f"{1+i}- {pokemons[i]['nome']}")

        escolha = int(input(f"{nome}, qual pokemon voce deseja escolher? "))

        if escolha > 0 and escolha <= len(pokemons):
            if escolha == escolha_bloqueada:
                print("Esse pokemon já foi escolhido, escolha outro")
            
            else:
                print(f"você escolheu o {pokemons[escolha-1]['nome']}")
                return escolha

        else:
            print("escolha invalida")
   
def batalhar(pokemons,escolha1, escolha2, treinador1, treinador2):     
    
    turno = 0

    while pokemons[escolha1-1]['hp'] > 0 and pokemons[escolha2-1]['hp'] > 0:
    
     if turno == 0:
        print(f"{treinador1}, escolha um golpe para atacar: ")
        atacante = pokemons[escolha1-1]
        defensor = pokemons[escolha2-1]
            
        for i in range(len(atacante['golpes'])):
            print(f"{1+i}- {atacante['golpes'][i]['nome']}")

        escolhaGolpe = int(input("Qual golpe voce deseja usar? "))
        vidarestante2 = int(defensor['hp'] - atacante['golpes'][escolhaGolpe-1]['ataque'])

        print(f"Você causou {atacante['golpes'][escolhaGolpe-1]['ataque']} de dano no {defensor['nome']}")
        print(f"O {defensor['nome']} agora tem {vidarestante2} de hp")

        pokemons[escolha2-1]['hp'] = vidarestante2
     else:
        print(f"{treinador2}, escolha um golpe para atacar: ")
        atacante = pokemons[escolha2-1]
        defensor = pokemons[escolha1-1]
        for i in range(len(atacante['golpes'])):
            print(f"{1+i}- {atacante['golpes'][i]['nome']}")

        escolhaGolpe = int(input("Qual golpe voce deseja usar? "))
        vidarestante1 = int(defensor['hp'] - atacante['golpes'][escolhaGolpe-1]['ataque'])

        print(f"Você causou {atacante['golpes'][escolhaGolpe-1]['ataque']} de dano no {defensor['nome']}")
        print(f"O {defensor['nome']} agora tem {vidarestante1} de hp")

        pokemons[escolha1-1]['hp'] = vidarestante1

    turno = 1 - turno

def encerrar_jogo(pokemons, escolha1, escolha2, treinador1, treinador2):
    print("O jogo acabou")
    
    if pokemons[escolha1-1]['hp'] <= 0:
        print(f"O {treinador2} venceu com o {pokemons[escolha2-1]['nome']}")
    
    else:
        print(f"O {treinador1} venceu com o {pokemons[escolha1-1]['nome']}")

