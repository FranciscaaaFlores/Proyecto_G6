def metricas(groundtruth, grillasolucion):
  R = groundtruth["R"]
  C = groundtruth["C"]
  indicesdesordenados = groundtruth["indices desordenados"]
  P_GT = groundtruth["P_GT"]

  #métrica de exactitud de posición
  #se recorre la grilla solución y cada vez que coincide con P_GT suma uno al contador. Al final, toma el contador total y divide por el total de piezas RxC
  def eposicion(R, C, grillasolucion):
    pcorrecta = 0
    for r in range(R):
      for c in range(C):
        if grillasolucion[r, c] == P_GT[r, c]:
          pcorrecta += 1

    A_pos = pcorrecta/ (R*C)
    return A_pos

  #exactitud de adyacencias
  def eadyacencias(grillasolucion):
    h = set()
    v = set()
    #extrae los pares horizontales de la grilla solución y de la matriz P_GT
    for r in range(R):
      for c in range(C - 1):
        h.add((grillasolucion[r, c], grillasolucion[r, c + 1]))

    #extrae los pares verticales  de la grilla solución y de la matriz P_GT 
    for r in range(R - 1):
      for c in range(C):
        v.add((grillasolucion[r, c], grillasolucion[r + 1, c]))
    
    return h, v

  #Los pares se guardan en dos conjuntos (sets), que luego se utilizan para comparar y contabilizar cuantos
  #pares de la grilla solución están en el set de la matriz P_GT
  adyacenciasHsol = eadyacencias(grillasolucion)[0]
  adyacenciasVsol = eadyacencias(grillasolucion)[1]
  adyacenciasHp = eadyacencias(P_GT)[0]
  adyacenciasVp= eadyacencias(P_GT)[1]

  contadordeady = 0
  for pareja in adyacenciasHsol:
    if pareja in adyacenciasHp:
      contadordeady += 1

  for pareja in adyacenciasVsol:
    if pareja in adyacenciasVp:
      contadordeady += 1

  #finalmente se divide por el total de adyacencias
  N_adj =  R * (C - 1) + (R - 1) * C
  A_adj = contadordeady / N_adj
  A_pos = eposicion(R, C, grillasolucion)

  print(f"A_pos = {A_pos:.4f}   A_adj = {A_adj:.4f}")
  return A_pos, A_adj

