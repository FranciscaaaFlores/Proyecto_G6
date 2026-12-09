import numpy as np
from skimage import data
from skimage import io
import matplotlib.pyplot as plt

def interpolacion(resultado,R,C,destimado):
  imagen=resultado.astype(float).copy()

  if destimado==0:
    return resultado
  else:
    H,W=imagen.shape[:2]

    #Se calcula el tamaño de cada celda y el tamaño útil del parche
    sh = H // R
    sw = W // C
    ph=sh-destimado
    pw=sw-destimado
    q = destimado // 2

    #Interpolación lineal en vertical entre columnas
    for col in range(1,C):
      izq=(col-1)*sw+q+pw-1 #borde derecho del parche izquierdo
      der=col*sw+q #borde izquierdo del parche derecho
      if der>izq+1:
        for x in range(izq+1,der):
          t=(x-izq)/(der-izq) #peso por posición horizontal
          imagen[:,x,:]=(1-t)*imagen[:,izq,:]+t*imagen[:,der,:]
      #Interpolación lineal en horizontal entre filas
      for fil in range(1,R):
        arr=(fil-1)*sh+q+ph-1 #borde inferior de parche superior
        aba=fil*sh+q #borde superior de parche inferior
        if aba>arr+1:
          for y in range(arr+1,aba):
            t=(y-arr)/(aba-arr) #peso segun posicion vertical
            imagen[y,:,:]=(1-t)*imagen[arr,:,:]+t*imagen[aba,:,:]

      #Interpolación bilineal en intersecciones
      for fil in range(1,R):
        arr=(fil-1)*sh+q+ph-1
        aba=fil*sh+q
        if aba>arr+1:
          for col in range(1,C):
            izq=(col-1)*sw+q+pw-1
            der=col*sw+q
            if der>izq+1:
              #Limites de referencias en un cruce
              y1=max(0,arr)
              y2=min(H-1,aba)
              x1=max(0,izq)
              x2=min(W-1,der)
              #Esquinas de referencia
              q11=imagen[y1,x1]
              q21=imagen[y1,x2]
              q12=imagen[y2,x1]
              q22=imagen[y2,x2]
              #Pondera pixeles en la intersección según pesos en Y y X
              for y in range(arr+1,aba):
                wy=(y-y1)/max(1,(y2-y1))
                for x in range(izq+1,der):
                  wx=(x-x1)/max(1,(x2-x1))
                  arrr=(1-wx)*q11+wx*q21
                  abbb=(1-wx)*q12+wx*q22
                  imagen[y,x,:]=(1-wy)*arrr+wy*abbb

    #Extiende los bordes exteriores
    if q>0:
      y0, y1 = q, (R - 1) * sh + q + ph - 1
      x0, x1 = q, (C - 1) * sw + q + pw - 1
      imagen[:y0, :, :] = imagen[y0:y0 + 1, :, :]
      imagen[y1 + 1:, :, :] = imagen[y1:y1 + 1, :, :]
      imagen[:, :x0, :] = imagen[:, x0:x0 + 1, :]
      imagen[:, x1 + 1:, :] = imagen[:, x1:x1 + 1, :]

    fuera=np.clip(imagen,0,255).astype(np.uint8)

    plt.figure(figsize=(5, 5))
    plt.imshow(imagen.astype("uint8"))
    plt.title("Reconstrucción del puzzle")
    plt.axis("off")
    plt.show()

    return np.clip(imagen, 0, 255).astype(np.uint8)