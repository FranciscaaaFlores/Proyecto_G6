import numpy as np
from skimage import data
from skimage import io
import matplotlib.pyplot as plt

#ESTIMAR D
def estimard(puzzle, R, C):
  #Estimar d
  posiblesd = [5, 3, 1] #no se considera el cero, sino que se prueban todos los casos en los que si podría haber cierta grilla.
  H0 = puzzle.shape[0]
  W0 = puzzle.shape[1]

  for d in posiblesd:
    Hpieza = H0 // R - d
    Wpieza = W0 // C - d
    q = d//2
    lineas = []

    #Recorre las posibles líneas horizontales, utilizando la posición en la que debiesen estar. Luego almacena el promedio de
    #las intensidades de esos píxeles.
    for r in range (1, R):
      v = q + r * Hpieza + (r-1) * d
      linea = puzzle[v: v + d, :]
      lineas.append(np.mean(linea))

    #Hace lo mismo que el for anterior pero con las líneas verticales
    for c in range(1, C):
      h = q + c * Wpieza + (c-1) * d
      linea = puzzle[:, h : h
       + d]
      lineas.append(np.mean(linea))

    #Si el promedio es menor al umbral definido experimentalmente, se asume que este es muy oscuro por lo que corresponde a franjas reales.
    if np.mean(lineas) < 10:
      return d

  #Si ningún d tiene franjas oscuras en las posiciones esperadas, se asume que no hay separación, es decir, que d = 0.
  return 0

#IDENTIFICAR GRILLA D
#detección de los bordes negros
def detector_grilla_dimensiones(puzzle):
  #se convierte la imagen a escala de grises si es a RGB, si ya está en escala de grises se pasa a float64
  if puzzle.ndim == 3:
    gris = np.mean(puzzle, axis=2)
  else:
    gris = puzzle.astype(np.float64)

  H1 = gris.shape[0]
  W1 = gris.shape[1]

  #Identificación de grilla
  x=np.zeros(W1)
  y=np.zeros(H1)

  for i in range(W1):
    x[i]=np.sum(gris[:,i])

  for j in range(H1):
    y[j]=np.sum(gris[j,:])

  #Coordenadas de las lineas verticales y horizontales
  vertical=[]
  horizontal=[]

  #se calcula un cortre (umbral) para separar las líneas oscuras del resto de la imagen
  u_x = np.min(x) + (np.mean(x) - np.min(x)) * 0.25
  u_y = np.min(y) + (np.mean(y) - np.min(y)) * 0.25

  #se registra cuales son las columnas y filas que son lo bastante oscuras como para ser parte de la grilla
  for i in range(W1):
    if x[i]<u_x:
      vertical.append(i)

  for j in range(H1):
    if y[j]<u_y:
      horizontal.append(j)

  n_columnas=[]
  n_filas=[]

  #Se cuentan cuantas líneas se encontraron tano verticalmente como horizontalmente
  if vertical:
    actual = [vertical[0]]
    for i in range(1, len(vertical)):
      if vertical[i] == vertical[i - 1] + 1:
        actual.append(vertical[i])
      else:
        n_columnas.append(int(np.mean(actual)))
        actual = [vertical[i]]
    n_columnas.append(int(np.mean(actual)))

  if horizontal:
    actual = [horizontal[0]]
    for i in range(1, len(horizontal)):
      if horizontal[i] == horizontal[i - 1] + 1:
        actual.append(horizontal[i])
      else:
        n_filas.append(int(np.mean(actual)))
        actual = [horizontal[i]]
    n_filas.append(int(np.mean(actual)))

  n_columnas=len(n_columnas)
  n_filas=len(n_filas)

  print("Grilla detectada")
#La parte a continuación esta comentada para no abrir más ventanas en la ejecución del main, sin embargo esta parte se encarga de graficar
#para comprobar que se había detectado bien la grilla.

  # plt.figure(figsize=(6, 6))
  # plt.imshow(puzzle.astype("uint8"))

  # # líneas verticales

  # for vx in vertical:
  #     plt.axvline(x=vx, color='red', linewidth=0.8, alpha=0.6)

  # # líneas horizontales

  # for hy in horizontal:
  #     plt.axhline(y=hy, color='lime', linewidth=0.8, alpha=0.6)

  # plt.title("Grilla")
  # plt.show()

  return vertical, horizontal, n_columnas, n_filas

#___________________________________________________________________________________________________________________________

def extraerparches(puzzle):
  #se comienza obteniendo las coordenadas de las franjas negras verticales y horizontales, con la función definida anteriormente para
  #detectar la grilla
  dimensiones=detector_grilla_dimensiones(puzzle)
  vertical=dimensiones[0]
  horizontal=dimensiones[1]


  grup_v=[]
  #se agrupan los píxeles pegados para saber dónde empieza y termina cada línea vertical
  if vertical:
    inicio=vertical[0] #se inicia el primer grupo con la primera columna oscura detectada
    fin=vertical[0]
    for i in range(1, len(vertical)):
      if vertical[i]==fin+1:
        fin=vertical[i]
      else:
        grup_v.append([inicio, fin])
        inicio=vertical[i]
        fin=vertical[i]
    grup_v.append([inicio, fin])

  grup_h=[]
  #se realiza lo mismo pero con las líneas horizontales
  if horizontal:
    inicio=horizontal[0]
    fin=horizontal[0]
    for i in range(1, len(horizontal)):
      if horizontal[i]==fin+1:
        fin=horizontal[i]
      else:
        grup_h.append([inicio, fin])
        inicio=horizontal[i]
        fin=horizontal[i]
    grup_h.append([inicio, fin])

  gris = np.mean(puzzle, axis=2)
  H = gris.shape[0]
  W = gris.shape[1]

  #si no se detecta franja en el borde inicial, se agrega una franja ficticia en -1 para que la primera pieza comience en el píxel 0
  if grup_v and grup_v[0][0]>0:
    grup_v.insert(0, [-1,-1]) #borde ficticio en -1 para que la pieza parta en 0
    #print(grup_v[0][0])
  if grup_h and grup_h[0][0]>0:
    grup_h.insert(0, [-1,-1])

  #si no se detecta franja en el borde final, se agrega una franja ficticia para que la última pieza llegue hasta el borde
  if grup_v and grup_v[-1][1]<W-1:
    #print(grup_v[-1][0])
    #print(W)
    grup_v.append([W,W])
  if grup_h and grup_h[-1][1]< H-1:
    #print(grup_h[-1][0])
    #print(H)
    grup_h.append([H,H])

  parches_sin_grilla=[] #para almacenar las piezas

  for f in range(len(grup_h)-1):
    for c in range(len(grup_v)-1):
      #se define el inicio y fin horizontal de la pieza
      if grup_v[c][1]==-1:
        inicio_hor=0
      else:
        inicio_hor=grup_v[c][1]+1
      fin_hor=grup_v[c+1][0]

      #se define el inicio y fin vertical de la pieza
      if grup_h[f][1]==-1:
        inicio_ver=0
      else:
        inicio_ver=grup_h[f][1]+1
      fin_ver=grup_h[f+1][0]

      #se corta la pieza y se guarda en la lista
      parche=puzzle[inicio_ver:fin_ver, inicio_hor:fin_hor]

      parches_sin_grilla.append(parche)

  #También se ha comentado la gráfica de los parches, pero esta gráfica muestra todas las piezas generadas.
  #graficar para verificar si se recortó bien
  num_filas = len(grup_h) - 1
  num_cols = len(grup_v) - 1

  #plt.figure(figsize=(6, 6))

  # for idx, parche in enumerate(parches_sin_grilla):
  #     if idx < num_filas * num_cols:
  #         plt.subplot(num_filas, num_cols, idx + 1)
  #         plt.imshow(parche.astype("uint8"))
  #         plt.axis('off') # Ocultamos los ejes de cada cuadrito para que se vea limpio

  # plt.suptitle("parches", fontsize=14)
  # plt.tight_layout()
  # plt.show()
  print("Parches extraídos")
  return parches_sin_grilla

#_________________________________________________________________________________________________

#FUNCIÓN PARA PODER UNIR
#Suponiendo que el anclaje se entrega como ((rs, cs), (rt, ct))
def evaluargradiente(parches, R, C, anclaje):
  #se comienza convirtiendo cada pieza a float
  parches = [p.astype(float) for p in parches]

  piezadeanclaje = anclaje[0][0] * C + anclaje[0][1] #indice de la pieza (viene en coordenadas)
  #se crea la grilla vacía (con -1) en donde se irá armando la solución final. Una vez creada coloca la pieza de anclaje en su posición (rt, ct)
  grillasolución = -np.ones((R, C), dtype = int)
  grillasolución[anclaje[1][0], anclaje[1][1]] = piezadeanclaje

  #se crea una lista que almacenará las piezas restantes que aún no son ubicadas
  totalpiezas = list(range(R*C))
  totalpiezas.remove(piezadeanclaje) #se elimina la pieza de anclaje porque ya esta en su posición fija

  #dif_derecha mide qué tan mal encaja pieza2 a la derecha de pieza1, en donde mientras menor sea el valor (costo) mejor es la unión
  def dif_derecha(pieza1, pieza2):
    union = pieza2[:, 0] -  pieza1[:, -1] #Transición entre borde derecho y borde izquierdo
    cambiopieza1 = pieza1[:, -1] -  pieza1[:, -2] #Cambio de la pieza1 justo antes del borde (h)
    cambiopieza2 = pieza2[:, 1] -  pieza2[:, 0] #Cambio de la pieza2 justo despúes del borde (h)
    grad = np.mean(np.abs(union - (cambiopieza1 + cambiopieza2)/2)** 0.3)
    color = np.mean(np.abs(union) ** 0.3)
    return grad + color #el costo considera tanto el gradiente como la similitud de valores de los bordes

   #dif_abajo mide qué tan mal encaja pieza2 abajo de pieza1, en donde mientras menor sea el valor (costo) mejor es la unión
  def dif_abajo(pieza1, pieza2):
    union = pieza2[0, :] -  pieza1[-1, :] #Transición entre borde de abajo y borde de arriba
    cambiopieza1 = pieza1[-1, :] -  pieza1[-2, :] #Cambio de la pieza1 justo antes del borde (v)
    cambiopieza2 = pieza2[1, :] -  pieza2[0, :] #Cambio de la pieza2 justo despúes del borde (v)
    grad = np.mean(np.abs(union - (cambiopieza1 + cambiopieza2)/2)** 0.3)
    color = np.mean(np.abs(union)** 0.3)
    return grad + color

  #****las diferencias se elevan a 0.3 para reducir el peso de diferencias grandes aisladas (Pomeranz et al.)

  #diferenciatotal calcula el costo promedio de poner "pieza" en (fila, col), para lo que compara con los vecinos ya colocados
  def diferenciatotal(fila, col, pieza):
    diferencia = []
    if fila > 0 and grillasolución[fila - 1, col] != -1:
      calcular = dif_abajo(parches[grillasolución[fila -1, col]], parches[pieza])
      diferencia.append(calcular)

    if fila < R-1 and grillasolución[fila + 1, col] != -1:
      calcular = dif_abajo(parches[pieza], parches[grillasolución[fila + 1, col]])
      diferencia.append(calcular)

    if col > 0 and grillasolución[fila, col - 1] != -1:
      calcular = dif_derecha(parches[grillasolución[fila, col - 1]], parches[pieza])
      diferencia.append(calcular)

    if col < C- 1 and grillasolución[fila, col + 1] != -1:
      calcular = dif_derecha(parches[pieza], parches[grillasolución[fila, col + 1]])
      diferencia.append(calcular)

    promedio = np.mean(diferencia)
    return promedio

#ensamblaje tipo greedy, mientras queden piezas restantes se va llenando la grilla
  while len(totalpiezas) != 0:
    menordiferencia = np.inf
    mejorvecino = 0
    filapieza = 0
    colpieza = 0
    indicepieza = 0

    for fila in range(R):
      for col in range(C):
        if grillasolución[fila, col] != -1: #Si la celda está ocupada se salta
          continue

        #buscar es un contador que cuenta cuántos vecinos ya están colocados alrededor de la pieza que se ubicaría en (fila, col)
        buscar = 0
        #se revisa cada vecino (arriba, abajo, izquierda, derecha), las condiciones evitan salirse de la grilla
        if fila > 0:
          if grillasolución[fila - 1, col] != -1: #Si la celda de arriba está ocupada (estando dentro de las dimensiones):
            buscar += 1
        if fila < R - 1:
          if grillasolución[fila + 1, col] != -1: #Si la celda de abajo está ocupada (estando dentro de las dimensiones);
            buscar += 1
        if col > 0:
          if grillasolución[fila, col - 1] != -1: #Si la celda de la izquierda está ocupada (estando dentro de las dimensiones):
            buscar += 1
        if col < C -1:
          if grillasolución[fila, col + 1] != -1: #Si la celda de la derecha está ocupada (estando dentro de las dimensiones):
            buscar += 1

        #si tiene al menos un vecino puesto, prueba qué pieza encaja mejor
        if buscar >= 1:
          for pieza in totalpiezas:
            diferencia = diferenciatotal(fila, col, pieza)

            #se prioriza la celda con más vecinos colocados. Si hay celdas con la misma cantidad, se elige la de menor costo
            if buscar > mejorvecino or (buscar == mejorvecino and diferencia < menordiferencia ):
              mejorvecino = buscar
              menordiferencia = diferencia
              filapieza = fila
              colpieza = col
              indicepieza = pieza

    #se coloca la mejor pieza elegida y se saca de las pendientes
    grillasolución[filapieza, colpieza] = indicepieza
    totalpiezas.remove(indicepieza)

    #____________________________________________
  #a continuación se intenta mejorar el resultado probando intercambios de piezas (sin mover el anclaje)
  for pasada in range(20):
    #Se tomará cada pieza en (R, C) y se comparara con otra, intercambiandola para
    #volver a evaluar su costo. Si el costo (la diferencia) disminuye, se quedará con
    #el cambio.
    for filp1 in range(R):
      for colp1 in range(C):

          for filp2 in range(R):
            for colp2 in range(C):

              if (filp1 == filp2 and colp1 == colp2) or (filp1 == anclaje[1][0] and colp1 == anclaje[1][1]) or (filp2 == anclaje[1][0] and colp2 == anclaje[1][1]):
                #si son la misma pieza, la pasamos. si es la pieza que da el anclaje también.
                continue

              pieza1 = grillasolución[filp1, colp1]
              pieza2 = grillasolución[filp2, colp2]

              dantesdelcambio = diferenciatotal(filp1, colp1, pieza1) + diferenciatotal(filp2, colp2, pieza2)

              #se prueba el intercambio entre ambas posiciones
              grillasolución[filp1, colp1] = pieza2
              grillasolución[filp2, colp2] = pieza1
              ddespuesdelcambio = diferenciatotal(filp1, colp1, pieza2) + diferenciatotal(filp2, colp2, pieza1)

              #si el costo no mejora, es decir, si sube o queda igual, se deshace el cambio.
              if ddespuesdelcambio >= dantesdelcambio:
                grillasolución[filp1, colp1] = pieza1
                grillasolución[filp2, colp2] = pieza2

  return grillasolución

#______________________________________________________________________________________________________________
#función encargada de todo el proceso: detecta la grilla, corta las piezas/parches, arma el orden y gráfica
def ensamblador1(puzzle, R, C, anclaje):
    print("Entrando al ensamblador")
    imagenpararesolver = puzzle

    #comienza llamando a estimard para determinar si hay grilla (y cuál es) o no
    destimado = estimard(imagenpararesolver, R, C) #se estima d
    #si no se detectó grilla (d = 0), se corta la imagen en partes iguales
    if destimado == 0:
        ph = imagenpararesolver.shape[0] // R
        pw = imagenpararesolver.shape[1] // C

        parches = []

        for fila in range(R):
            for col in range(C):
                parche = imagenpararesolver[fila * ph : (fila + 1) * ph, col * pw :(col + 1) * pw]
                parches.append(parche)

    #si hay grilla, se recortan las piezas usando las líneas detectadas
    else:
        parches = extraerparches(imagenpararesolver)#se extraen los parches con el detector de grillas

    grillasolucion = evaluargradiente(parches, R, C, anclaje) #se aplica la versión final del costo de compatibilidad

    #se arma la imagen final
    resultado = reconstruir_con_grilla(imagenpararesolver, parches, grillasolucion, R, C, destimado)

    # plt.figure(figsize=(8, 8))
    # plt.imshow(resultado.astype("uint8"))
    # plt.title("Solución")
    # plt.axis("off")
    # plt.show()

    return resultado, grillasolucion, destimado

#____________________________________________________________________________________________
#para poder interpolar, toma las piezas ya ordenadas y las coloca en una arreglo del tamaño original (dejando espacio para las franjas de su d correspondiente)
def reconstruir_con_grilla(imagenpararesolver, parches, grillasolucion, R, C, d):
    print(f"Reconstruyendo con d = {d}")
    H, W = imagenpararesolver.shape[:2]
    #se calcula el tamaño de cada celda y de cada pieza descontando el interleave
    sh = H // R
    sw = W // C
    ph = sh - d
    pw = sw - d
    q = d // 2

    resultado_grilla = np.zeros((H, W, 3), dtype=np.float64)

    for fila in range(R):
        for col in range(C):
            #obtiene qué pieza va en (fila, col) y calcula su esquina superior izquierda (y0, x0)
            idx = grillasolucion[fila, col]
            y0 = fila * sh + q
            x0 = col * sw + q
            #copia el parche de tamaño (ph, pw) de la pieza en el arreglo final, lo que no se rellena queda en negro (que son justamente los espacios del interleave)
            resultado_grilla[y0 : y0 + ph, x0 : x0 + pw] = parches[idx][:ph, :pw, :3]

    return resultado_grilla