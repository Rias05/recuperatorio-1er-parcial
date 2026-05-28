
from pokemones import *
from validaciones import*
def mostrar_menu():

    print("""
===== MENÚ DE HÉROES =====

1 - importar pokemones
2 - mostrar pokemones
3 - agregar pokemon
4 - eliminar pokemon
5 - Ordenar la lista de pokémons por nombre (alfabéticamente de la Z a la A)
6 - Ver pokemon más pesado de los de tipo agua
7 - Ver pokemon con más fuerza de ataque
8 - Listar sólo los pokemones de una región en particular de una manera amena para el usuario
9 - salir
    """)


def mostrar_pokemones(lista:list):

    for i in range(len(lista)):

        print(f"Nombre: {lista[i][0]}\nTipo: {lista[i][1]}\nAltura: {lista[i][2]} cm\nPeso: {lista[i][3]}kg \nNivel: {lista[i][4]}\nFuerza ataque: {lista[i][5]}\nRegion: {lista[i][6]}\n{"-" *20}")
#mostrar_pokemones(lista_pokemon)



def mostrar_pokemon(lista:list):


        print(f"Nombre: {lista[0]}\nTipo: {lista[1]}\nAltura: {lista[2]} cm\nPeso: {lista[3]}kg \nNivel: {lista[4]}\nFuerza ataque: {lista[5]}\nRegion: {lista[6]}\n{"-" *20}")
#mostrar_pokemon(lista_pokemon[0])

'''
referencias de índice
# 0 -> nombre
# 1 -> tipo
# 2 -> altura
# 3 -> peso
# 4 -> nivel
# 5 -> fuerza_ataque
# 6 -> region
'''
        
        
        