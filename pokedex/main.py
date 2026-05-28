
from imprimir import*
from app import*

def main():

        opcion = 0
        bandera = False

        while opcion != 9:

                mostrar_menu()
                opcion = validar_ingreso_rangoint(1,9," ingrese una opcion del menu")
                
                if opcion == 1: 

                        importar_lista()
                        bandera = True

                elif opcion == 2 and bandera:
                        mostrar_pokemones(lista_pokemon)

                elif opcion == 3 and bandera:
                        
                        agregar_pokemon (lista_pokemon)
                
                elif opcion == 4 and bandera:
                        
                        nombre = get_string("ingrese nombre del pokemon:","error al ingresar nombre:",10000)
                        eliminar_pokemon(lista_pokemon,nombre)

                elif opcion == 5 and bandera:
                        
                        ordernar_por_nombre(lista_pokemon,0)

                elif opcion == 6 and bandera:

                        tipo_agua = buscar_por_region(lista_pokemon,"Agua")
                        pokemon_mas_fuerza = elemento_maximo_indice(tipo_agua,3)
                        mostrar_pokemon (pokemon_mas_fuerza)
                
                elif opcion == 7 and bandera: 

                        #Ver pokemon con más fuerza de ataque
                        pokemon_mas_fuerza = elemento_maximo_indice(lista_pokemon,5)
                        mostrar_pokemon(pokemon_mas_fuerza)

                elif opcion == 8 and bandera:

                        region = get_string("ingrese region del pokemon: ","errror ingrese nuevamente la region: ",1000)
                        lista = buscar_por_region(lista_pokemon,region)
                        mostrar_pokemones(lista)
                        
                        
                elif opcion == 9 :
                        print("saliendo........")

main()