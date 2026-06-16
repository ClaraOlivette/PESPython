'''
Exercício 08: Implemente um algoritmo que leia a quantidade
de partidas de um campeonato de futebol e indique a
quantidade de minutos total (de todas as partidas juntas).
Considere que cada partida terá sempre o mesmo tempo.
Comente seu algoritmo.
'''

pt = int (input ("Quantas partidas teve o jogo?")) # pt: Quantidade de partidas
min = int (input ("Quantos minutos tem uma partida?")) # min: Quantidade de minutos de uma partida
tempo = pt * min # tempo: Tempo total de jogo
print ("O total de minutos do jogo foi de", tempo)
