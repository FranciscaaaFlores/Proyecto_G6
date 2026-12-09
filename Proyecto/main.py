from skimage import data
import matplotlib.pyplot as plt
import time
#Importamos las funciones de cada archivo py
from randomizador import randomizador, guardarcaso
from ensamblador import ensamblador1
from interpolacion import interpolacion
from metricas import metricas

#Aca se selecciona la imagen, en este caso para las pruebas internas utilizamos solo imagenes de skimage.
imagen = data.coffee()
nombreimagen = "café" #Nombre de la imagen para despúes poder guardar el puzzle y el groundtruth en la carpeta de casos

#Parámetos modificables:
#1) Dimensión del puzzle. En el caso de que se intenté ingresar RxC tal que las dimensiones de los parches/piezas no se encuentran
#entre 64 y 512, se rechaza. De lo contrario, se procede a la secuencia de ensamblaje.
R = 5
C = 7
#2) Interleave. Como se menciona en el enunciado, este puede tomar los valores de 0, 1, 3, 5.
d = 1
#3) Semilla. En las pruebas internas es la que determina donde quedará el anclaje, permite realizar puzzles reproducibles.
semilla = 4

puzzle, groundtruth, anclaje = randomizador(imagen, R, C, d, semilla)
nombre = f"{nombreimagen}_{R}x{C}_d{d}_s{semilla}" 
guardarcaso(puzzle, groundtruth, anclaje, nombre) #Esta función se creó para pruebas internas, guarda el puzzle y el groundtruth como archivo

ti = time.time() 
resultado, P, destimado = ensamblador1(puzzle, R, C, anclaje) 
print(f"Tiempo de ensamblado: {time.time() - ti:.2f} segundos")
print("d estimado:", destimado, " d real:", d)
print("Matriz P estimada:\n", P)

interpolada = interpolacion(resultado, R, C, destimado)
metricas(groundtruth, P)
#La salida es la imagen solución con sus métricas, cada función internamente tiene prints que ayudan a ver la evolución. Se han comentado las
#gráficas propias de cada etapa con el fin de no generar tantas ventanas a la salida.

