from skimage import data
import matplotlib.pyplot as plt
import time
from ensamblador import ensamblador1
from interpolacion import interpolacion
from metricas import metricas
from skimage import io
from pathlib import Path
import numpy as np

#Archivo main para puzzles ya hechos anteriormente, ejemplo de uso:

#Una vez subido el archivo a la misma carpeta en donde se tienen los códigos, se coloca su nombre en el texto a continuación:
archivo = Path(__file__).parent / "P3_IMG_2387_crop.tif_5x5_d5_s2.png"

#El Segundo paso, es ajustar los parámetos de las dimensiones:
#1) Dimensión del puzzle (filas, columnas), deben coincidir con el número total de filas y columnas, de lo contrario la reconstrucción falla.
R = 5
C = 5

puzzle = io.imread(archivo)[:, :, :3]

#Ingresar la pieza de anclaje como una tupla ((rs, cs), (rt, ct)), donde (rs, cs) es la posición de la pieza en el puzzle de entrada y (rt, ct) su posición en la reconstrucción.
#Considerar además que en los códigos implementados, los índices de las piezas parten de 0, por lo que si se ha utilizado una convención de índices que
#parten en 1 para el anclaje y las demás piezas, se debe restar 1 a cada coordenada.
anclaje = ((3, 3), (4, 0)) 

ti = time.time()
resultado, P, destimado = ensamblador1(puzzle, R, C, anclaje)
print(f"Tiempo de ensamblado: {time.time() - ti:.2f} s")
print("d estimado:", destimado)
print("Matriz P estimada:")
print(P)
interpolada = interpolacion(resultado, R, C, destimado)
