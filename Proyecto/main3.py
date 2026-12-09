import time
#Importamos las funciones de cada archivo py
from randomizador import randomizador, guardarcaso
from ensamblador import ensamblador1
from interpolacion import interpolacion
from metricas import metricas
from skimage import io
from pathlib import Path

#Este script crea puzzles de imagenes externas
archivo = Path(__file__).parent / "P3_IMG_2387_crop.tif"  #la foto que se quiere hacer puzzle tiene que estar en la misma carpeta que main3.py
imagen = io.imread(archivo)[:, :, :3]
nombreimagen = "P3_IMG_2387_crop"

#Parámetos modificables:
#1) Dimensión del puzzle. En el caso de que se intenté ingresar RxC tal que las dimensiones de los parches/piezas no se encuentran
#entre 64 y 512, se rechaza. De lo contrario, se procede a hacer el puzzle (el cual se guarda en la carpeta de casos) y se realiza el ensamblado.
R = 5
C = 5
#2) Interleave. Como se menciona en el enunciado, este puede tomar los valores de 0, 1, 3, 5.
d = 5
#3) Semilla. En las pruebas internas es la que determina donde quedará el anclaje, permite realizar puzzles reproducibles.
semilla = 2

puzzle, groundtruth, anclaje = randomizador(imagen, R, C, d, semilla)
nombre = f"{nombreimagen}_{R}x{C}_d{d}_s{semilla}" 
guardarcaso(puzzle, groundtruth, anclaje, nombre) #Esta función se creó para pruebas internas, guarda el puzzle y el groundtruth como archivo

t0 = time.time() 
resultado, P, destimado = ensamblador1(puzzle, R, C, anclaje) 
print(f"Tiempo de ensamblado: {time.time() - t0:.1f} s")
print("d estimado:", destimado, " d real:", d)
print("Matriz P estimada:\n", P)

interpolada = interpolacion(resultado, R, C, destimado)
metricas(groundtruth, P)
#La salida es la imagen solución con sus métricas, cada función internamente tiene prints que ayudan a ver la evolución. Se han comentado las
#gráficas propias de cada etapa con el fin de no generar tantas ventanas a la salida.

