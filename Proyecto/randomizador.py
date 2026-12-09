import numpy as np
from skimage import data
from skimage import io
import matplotlib.pyplot as plt

#RANDOMIZADOR
#______________________________________________________________________________________

def randomizador(imagenRGB, R, C, d, semilla):
  np.random.seed(semilla)
  #los parámetros están definidos tal como se indican en el enunciado del proyecto
  H0 = imagenRGB.shape[0]
  W0 = imagenRGB.shape[1]

  s_h = int(np.floor(H0/R))
  s_w = int(np.floor(W0/C))

  #Dimensiones del parche útil
  p_h = s_h - d
  p_w = s_w - d

  #El enunciado decía que se debía rechazar de forma explícita si el randomizador produce parches fuera del rango permitido o dimensiones no válidas
  #por esa razón se han implementado los siguientes if, que en el caso de no poder recortar la imagen en parches con dimensiones comprendidas
  #entre los 64 y 512 píxeles, se rechaza.
  if p_h < 64 or p_h > 512:
    print("Dimensiones del parche útil no están entre 64 y 512 píxeles")
    return

  if p_w < 64 or p_w > 512:
    print("Dimensiones del parche útil no están entre 64 y 512 píxeles")
    return

  #Con los parámetros del parche definidos, se calculan las dimensiones del crop centrado:
  H = R * s_h
  W = C * s_w


  q = d//2 #La división enteraa permite que queden q píxeles negros antes del parche y q + 1 después

  #El parche comienza q píxeles después del borde superior e izquierdo.
  Hi = (H0 - H)//2
  Wi = (W0 - W)//2

  imagencrop = imagenRGB[Hi: Hi + H, Wi: Wi + W]

  #Se crean los parches a partir de imagen con el crop central, en donde en cada celda s_h × s_w, el parche comienza q píxeles después del borde superior e izquierdo.
  parches = []
  for r in range(R):
    for c in range(C):
      iniciah = (r * s_h) + q
      iniciaw = (c * s_w) + q

      parche = imagencrop[iniciah: iniciah + p_h, iniciaw: iniciaw + p_w]
      parches.append(parche)

  parches = np.array(parches)
  piezas = R*C
  ioriginales = np.arange(piezas) #Los índices de todos los parches en su posición original
  idesordenados = np.random.permutation(ioriginales)
  lista = idesordenados.astype(int).tolist()

  parchesdesordenados = parches[idesordenados]

  imagenpararesolver = np.zeros((imagencrop.shape[0], imagencrop.shape[1], 3))

  ides = 0
  for r in range(R):
    for c in range(C):
      iniciah = (r * s_h) + q
      iniciaw = (c * s_w) + q

      imagenpararesolver[iniciah: iniciah + p_h, iniciaw: iniciaw + p_w] = parchesdesordenados[ides]
      ides += 1

  P_GT = np.argsort(idesordenados).reshape(R, C) #Matriz de la solución correcta
  groundtruth = {"semilla": semilla, "R": R, "C": C, "d": d, "indices desordenados": lista, "P_GT": P_GT}

  #para el anclaje solicitado, se genera un número aleatorio entre el número total de piezas. Se calcula su posición original y su posición en el puszzle.
  ialeatorio = np.random.randint(0, R*C)
  piezacualquiera = lista[ialeatorio]

  foriginal = piezacualquiera // C #División entera para sacar la fila original, ej: pieza 9, R = 5, C = 4 (20 piezas, de indices 0 a 19) -> fila = 9//4 = 2, columna = 9%4 = 1
  coriginal = piezacualquiera % C

  fpuzzle = ialeatorio // C
  cpuzzle = ialeatorio % C

  anclaje = ((fpuzzle, cpuzzle), (foriginal, coriginal))

  return imagenpararesolver, groundtruth, anclaje

#___________________________________________________________________________________________________________________
#Para efectos de prueba se realizó la función a continuación:

from pathlib import Path
import json

def guardarcaso(puzzle, groundtruth, anclaje, nombre):
    Path("casos/puzzles").mkdir(parents=True, exist_ok=True) #Crea las carpetas si no existen
    Path("casos/groundtruth").mkdir(parents=True, exist_ok=True)

    io.imsave(f"casos/puzzles/{nombre}.png", puzzle.astype("uint8")) #Se guarda el puzzle desordenado

    datos = {
        **groundtruth,
        "P_GT": groundtruth["P_GT"].tolist(),
        "anclaje": anclaje,
    }
    with open(f"casos/groundtruth/{nombre}.json", "w") as f:
        json.dump(datos, f)

#esta función guarda los casos (el puzzle, y el groundtruth)