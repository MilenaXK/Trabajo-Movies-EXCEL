import pandas as pd

#LECTURA

#leemos las hojas del excel
movies_1900s = pd.read_excel("movies.xlsx", sheet_name="1900s")
movies_2000s = pd.read_excel("movies.xlsx", sheet_name="2000s")
movies_2010s = pd.read_excel("movies.xlsx", sheet_name="2010s")

#primeras 5 filas de la hoja 2000s
print("Primeras 5 filas de la hoja 2000s:")
print(movies_2000s.head())

#cuántas filas tiene la hoja 2010s
print("\nCantidad de filas en la hoja 2010s:")
print(len(movies_2010s))



#UNIFICACION DE DATOS

# unir tres hojas en un solo df
df_movies = pd.concat([movies_1900s, movies_2000s, movies_2010s])

#guardar primeras 10 filas en una variable y mostrar
primeras_10 = df_movies.head(10)
print("\nPrimeras 10 filas del DataFrame combinado:")
print(primeras_10)



#ANALISIS

#cuenta cuántas películas hay por país
print("\nCantidad de películas por país:")
print(df_movies['Country'].value_counts())

#5 directores con más películas en la hoja 2010s
print("\nTop 5 directores con más películas (2010s):")
print(movies_2010s['Director'].value_counts().head))

#ordenar peliculas mayor a menor y mostrar 5 primeras
print("\nTop 5 películas con mayor IMDB Score:")
print(df_movies.sort_values(by="IMDB Score", ascending=False).head(5))



#AGRUPACIÓN

#promedio IMDB Score país
print("\nPromedio de IMDB Score por país:")
print(df_movies.groupby("Country")["IMDB Score"].mean())

#cantidad pelicula por decada, guarda en columna nueva decade
df_movies["Decade"] = (df_movies["Year"] // 10) * 10

print("\nCantidad de películas por década:")
print(df_movies["Decade"].value_counts().sort_index())



#LIMPIEZA Y EXPORTACIÓN

#muestra de información general del df
print("\nInformación general del DataFrame:")
print(df_movies.info())

#creacion de df limpio quitando valores vacíos en el IMDB Score
df_limpio = df_movies.dropna(subset=["IMDB Score"])

#exportar a excel
df_limpio.to_excel("movies_limpio.xlsx", index=False)
print("\nArchivo 'movies_limpio.xlsx' exportado correctamente.")