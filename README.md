# Proyecto_G6

Implementación en Python de un solver para reconstruir mosaicos fragmentados de tamaño R x C, un ancho de separación y un anclaje inicial.

Estructura:
1 **Generación de problemas y ground truth ("randomizador", "estimard")**

-Aplica un recorte centrado sobre la imagen de entrada y divide la grilla en R x C celdas.

-Extrae los parches útiles respetando el ancho de separación d y el desplazamiento q, permuta aleatoriamente las piezas y genera la información del ground truth junto a un anclaje conocido.

-Estima automáticamente d evaluando las lineas de separación esperadas.

**Identificación de grilla y extracción de parches ("detector_grilla_dimensiones", extraerparches)**

-Calcula los perfiles acumulados de intensidad en filas y columnas para detectar las lineas de separación (aplicando un umbral relativo del 25% sobre el rango entre mínimo y promedio.

-Recorta los parches útiles entre líneas detectadas (o mediante subdivisión uniforme cuando d=0).

**Ensamblaje y reconstrucción (evaluargradiente, ensamblador, reconstruir_con_grilla, interpolacion)**

-**ensamblador ("evaluargradiente"): Ordena las piezas en el espacio RGB, partiendo desde el anclaje mediante selección greedy, priorizando mayor cantidad de vecinos colocados y menor costo de borde dado por la diferencia de color más continuidad de grandiente interno, seguida de intercambios locales de pares. Finalmente se reconstruye con interpolación lineal y bilineal de franjas y extensión de bordes.

**Evaluación ("metricas")**

Se compara "grillasolución" con "groundtruth" mediante métricas de posición y adyacencias.


**Requisitos para la ejecución**

**Dependencias principales:**

`numpy`, `scipy`/`scikit-image` (`skimage`), `matplotlib`, `opencv-python` (`cv2`)

**Uso:** Ejecutar los códigos de manera secuencial. En caso de tener la imagen ordenada como entrada, probar el randomizador que se encuentra en la carpeta proyecto, en main.py.

En caso de contar con la imagen desordenada, ingresar la imagen y los parámetros a la función ensamblador1 que se encuentra en la carpeta proyecto, en main.py.

Para probar las partes del código, probar en el siguiente orden:

-randomizador (Carpeta proyecto, archivo randomizador)

-estimard (Carpeta proyecto, archivo ensamblador)

-extraerparches (Carpeta proyecto, archivo ensamblador)

-evaluargradiente (Carpeta proyecto, archivo ensamblador)

-reconstruir_con_grilla (Carpeta proyecto, archivo ensamblador)

-interpolacion (Carpeta proyecto, archivo interpolacion)

**Entradas y parámetros**

-Imagen: Arreglo de imagen de entrada RGB

-R:Entero correspondiente al número de filas

-C:Entero correspondiente al número de columnas.

-Anclaje: Pieza conocida y su posición fija en la grilla inicial para anclar el ensamblado y evitar desplazamientos globales. Permite fijar la posición absoluta de la imagen y sirve como punto de partida del ensamblado. En el código implementado se ha utilizado la convención en donde los índices comienzan en 0. Se debe entregar como una tupla ((rs, cs), (rt, ct)), donde (rs, cs) es la posición de la pieza en el puzzle de entrada y (rt, ct) su posición en la reconstrucción.

**Otros parámetros opcionales integrado en otras funciones:**

-d: Integrado en "randomizador", corresponde al ancho de separación entre piezas adyacentes.

-semilla: Integrado en "randomizador", es la semilla del generador aleatorio para reproducibilidad.

-n_intercambios: Integrado en "evaluargradiente", corresponde a la cantidad de pasadas de refinamiento para ordenar los parches. De querer modificarse, se debe cambiar el número dentro del range de pasadas.

-destimado: Integrado en "interpolacion", corresponde al ancho de separación estimado para definir franjas previo a intepolar.
**Descripción de salidas**
El código proporciona 4 salidas principales:
1. Tiempo de ensamblado: Texto con el tiempo que tardó el programa desde que comenzó a ejecutarse hasta que generó la imagen del puzzle reconstruido.
2. d estimado vs d real: Texto el que se indica el d estimado por las funciones implementadas vs el d que tenía el puzzle original.
3. Matriz P estimada: matriz de tamaño R × C en la que cada elemento indica qué pieza del mosaico de entrada se ubicó en esa posición, numeradas por filas desde 0.
4. Figura de la reconstrucción del puzzle: imagen reconstruida, con las mismas dimensiones que el mosaico de entrada, con las franjas de separación rellenas mediante interpolación.

**Métricas de evaluación**
Para cuantificar qué tan bien se reconstruye la grilla respecto a *ground truth* se utiliza la función "metricas(groundtruth, grillasolucion)" que calcula dos indicadores complementarios en el rango [0,1] donde 1 corresponde a una coincidencia perfecta:

**Exactitud de posición:** Mide la proporción de celdas (r,c) de la grilla de tamaño R x C, donde la pieza asignada en "grillasolucion" coincide exactamente con su índice real.

**Exactitud de adyacencias:** Evalúa qué fracción de los pares de piezas vecinas horizontales y verticales presentes en la imagen original se conservan en "grillasolucion" 
