from metodos import *

pokemons = [squirtle, butterfree, pidgeot]

treinador1 = input("Qual o nome do jogador 1? ")
treinador2 = input("Qual o nome do jogador 2? ")

escolha1 = escolher_pokemon(pokemons,treinador1) #squirtle
escolha2 = escolher_pokemon(pokemons,treinador2,escolha1) #pidgeot

print(f"A escolha do jogador 1 foi {pokemons[escolha1-1]['nome']} || {pokemons[escolha1-1]['hp']} de hp")
print(f"A escolha do jogador 2 foi {pokemons[escolha2-1]['nome']} || {pokemons[escolha2-1]['hp']} de hp")

batalhar(pokemons,escolha1, escolha2, treinador1, treinador2)

encerrar_jogo(pokemons, escolha1, escolha2, treinador1, treinador2)