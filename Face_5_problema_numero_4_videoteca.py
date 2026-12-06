# Problema numero 4 videoteca 
# En este proyecto la idea es hacer una matrix que contengan videos de una videoteca
# donde estan los datos nombre de la pelicula,anio,clasificacion, genero, con el fin 
# de poder filtrar sobre 2 condiciones la primera es que tenga clasificacion mayor a 
# o igual a8 y videos relativamente nuevos de 2020 en adelante con el 
# fin de contar y mostrar los videos que cumplen con la condicion. 

matrix=[["Interestelar",2014,9.0,"Ciencia ficcion"],["Dune",2021,8.0,"Ciencia ficcion"],
        ["Oppenheimer",2023,8.5,"Drama"],["El origen",2010,8.8,"Ciencia ficcion"],["Joker",2019,7.5,"Drama"],
        ["Avatar El camino de agua",2022,7.6,"Ciencia ficcion"],["Parasitos",2019,8.5,"Suspenso"],
        ["Spider-Man-No Way Home",2021,8.2,"Accion"],["Gladiador 2",2024,6.8,"Accion"],
        ["La sociedad de la nieve",2023,8.0,"Drama"]
]
UMBRAL_ANIO = 2020
UMBRAL_CALIFICACION = 8

def filtrar_peliculas (matrix,umbral_anio,umbral_clasificacion):
    """
    Filtra películas de una matriz según el año de lanzamiento
    y la calificación mínima establecida.

    Parámetros:
        matrix: lista de películas con título, año, calificación y género.
        umbral_anio: año mínimo de lanzamiento.
        umbral_clasificacion: calificación mínima requerida.

    Retorna:
        Una lista con las películas que cumplen ambas condiciones.
    """
    peliculas_filtradas=[]
    for pelicula in matrix:
        anio=pelicula[1]
        clasificacion=pelicula[2]
        if anio >= umbral_anio and clasificacion >= umbral_clasificacion:
            peliculas_filtradas.append(pelicula)
    return peliculas_filtradas
peliculas_encontradas = filtrar_peliculas(matrix,UMBRAL_ANIO,UMBRAL_CALIFICACION)
cantidad = len(peliculas_encontradas)
print("Cantidad de películas encontradas:", cantidad)

for pelicula in peliculas_encontradas:
    titulo=pelicula[0]
    anio=pelicula[1]
    clasificacion=pelicula[2]
    genero=pelicula[3]
    print (f"Título: {titulo} | Año: {anio} | Calificación: {clasificacion} | Género: {genero}")
