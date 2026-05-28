

from validaciones import*
from pokemones import lista_pokemon

def importar_lista()->None:

    '''
    importamos la lista que usaremos en el programa
    Args:
        no recibe ningun parametro
    returns
        no retorna nada
    '''
    from pokemones import lista_pokemon



#def agregar_pokemon(lista:list):
def agregar_pokemon(lista:list):
    '''
    Permite ingresar un nuevo pokemon a la lista principal.

    args: 
        lista : lista dde pokemoens

    returns: 
            no retorna nada
    
    '''

#“Johto”, “Kanto”, “Sinnoh” o “Hoenn”
    nombre = get_string("ingrese nombre del pokemon:","error al ingresar nombre:",10000)
    tipo = get_string("ingrese tipo de pokemon","error ingrese letras: ",1000)
    
    nivel = validar_ingreso_rangofloat(0,1000,"ingrese nivel de pokemon: ")
    peso = validar_ingreso_rangofloat(0,10000,"ingrese peso del pokemon; ")
    altura = validar_ingreso_rangofloat(0,10000,"ingrese la altura: ")
    fuerza_ataque = validar_ingreso_rangofloat(0, 10000,"ingrese la fuerza de ataque: ")
    

    region = get_string("ingrese la region del pokemon :","error, tiene que ser letras; ",11000)


    while region != "Johto" or region != "Kanto" or region != "Sinnoh" or region != "Hoenn":
        region = get_string("ingrese la region del pokemon: ","error con la region; ",11000)


    pokemon = [
        nombre,
        tipo,
        altura,
        peso,
        peso,
        nivel,
        fuerza_ataque,
        region
    ]

    lista.append(pokemon) 


def eliminar_pokemon(lista:list,nombre:str):


    '''
    Descripción:
    Permite eliminar un pokemon de la lista mediante su nombre.

    Args:
        lista: lista de pokemones.
        nombre: nombre del pokemon a eliminar.

    Returns:
        No retorna nada.
'''
    bandera = False


    dato_a_eliniar = 0
    for i in range(len(lista)):
        for j in range(len(lista[0])):
            if nombre == lista[i][j]:
                dato_a_eliniar = i
                bandera = True
        break
    if bandera == False:
        input("ese nombre no se encuentra, ingrese nuevamene el nombre: ")
    else:
        print("nombre eliminado")
    lista.pop(dato_a_eliniar)   


def ordernar_por_nombre(lista:list,indice:int):
    

    ''' Descripción: 
            Ordena la lista de pokemones de forma ascendente según el índice recibido. 

        Args: 
            lista: lista de pokemones. indice: posición utilizada para ordenar. 
        Returns: 
            No retorna nada.
    '''
    for i in range( len(lista)-1 ):
        for j in range(i+1 ,len(lista)):
            if lista[i][indice] > lista[j][indice]:
                # swap
                #print(lista[i][indice])
                aux = lista[i]
                lista[i] = lista[j]
                lista[j] = aux   

#ordernar_por_nombre(lista_heroes,0)
#imprimir_matriz(lista_heroes)
#mostrar_heroes(lista_heroes)
def elemento_maximo_indice(lista:list,indice:int):


    '''
    Descripción: 
        Busca el elemento máximo de la lista según el índice recibido. 
    Args: 
        lista: lista de pokemones 
        indice: posición que se utilizará para comparar 
    Returns: 
            Retorna el pokemon con el valor máximo. 
    '''
    
    maximo = lista[0][indice]
    datos_max =[]

    for i in range(len(lista)):
            
            if lista[i][indice] > maximo:
                
                maximo = lista[i][indice]
                maximo_guardado = lista[i]
    
    datos_max= maximo_guardado

    return datos_max


def elemento_minnimo_indice(lista:list,indice:int)->list:
    
    minimo = lista[0][indice]
    datos_min = []

    for i in range(len(lista)):
            
            if lista[i][indice] < minimo:

                minimo = lista[i][indice]
                minimo_guardado = lista[i]


    datos_min = minimo_guardado
    return datos_min


def buscar_por_region(lista:list,region:str)->list:
    '''
    Busca pokemones que pertenezcan a una región específica. 
    
    Args: 
        lista: lista de pokemones. 
        region: región a buscar
    
    Returns: 
        Retorna una lista con los pokemones encontrados

    '''
    pokemon_por_region = []
    bandera = True

    for i in range(len(lista)):
        for j in range(len(lista[0])):
            
            if region == lista[i][j]:
                
                pokemones =  lista[i]
                pokemon_por_region.append(pokemones)   
            
            else:
                
                bandera = False

    if bandera == False:
        
        print("no se encontro")


        
    return pokemon_por_region

#lista = buscar_por_region(lista_pokemon,"dadaas")
#print(lista)  





