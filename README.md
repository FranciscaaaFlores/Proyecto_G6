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

**Uso:**
Para probar las partes del código, probar en el siguiente orden:

-randomizador (Carpeta proyecto, archivo randomizador)

-estimard (Carpeta proyecto, archivo ensamblador)

-extraerparches (Carpeta proyecto, archivo ensamblador)

-evaluargradiente (Carpeta proyecto, archivo ensamblador)

-reconstruir_con_grilla (Carpeta proyecto, archivo ensamblador)

-interpolacion (Carpeta proyecto, archivo interpolacion)

El proyecto incluye tres scripts principales, ubicados en la carpeta Proyecto. Todos utilizan las mismas funciones (randomizador, ensamblador1, interpolacion y metricas), la diferencia es el tipo de entrada.

### 1. "main.py": pruebas con imágenes de scikit-image
Genera un puzzle a partir de una imagen de skimage.data (por ejemplo, data.astronaut()), lo guarda en la carpeta "casos", lo reconstruye y evalúa el resultado con el ground truth.

- **Parámetros a modificar:** la imagen, R, C, d y semilla.
- **Salidas:** tiempo de ensamblado, d estimado vs. d real, matriz P estimada, imagen reconstruida y métricas (A_pos y A_adj).

### 2. "main2.py": reconstrucción de un puzzle ya desordenado
Reconstruye un puzzle externo, sin conocer su ground truth. Es el script para resolver puzzles entregados de forma externa.

- El archivo del puzzle debe estar en la misma carpeta que main2.py, y su nombre se indica en la variable "archivo".
- **Parámetros a modificar:** R y C (deben coincidir con las dimensiones reales del puzzle) y el anclaje, como tupla ((rs, cs), (rt, ct)) con índices desde 0. Si el anclaje se entrega con índices desde 1, se debe restar 1 a cada coordenada.
- **Salidas:** tiempo de ensamblado, d estimado, matriz P estimada e imagen reconstruida.

### 3. "main3.py": pruebas con imágenes (no puzzles) externas
Genera un puzzle a partir de una imagen propia (por ejemplo, un archivo .tif o .png), lo guarda en la carpeta "casos" como PNG, lo reconstruye y evalúa el resultado con el ground truth.

- La imagen debe estar en la misma carpeta que main3.py, y su nombre se indica en la variable "archivo".
- **Parámetros a modificar:** nombreimagen (nombre con el que se guardarán los archivos), R, C, d y semilla.
- Si la imagen es muy grande, el randomizador puede rechazar la configuración (los parches deben medir entre 64 y 512 píxeles). En ese caso, se deben aumentar R y C o reducir el tamaño de la imagen.
- **Salidas:** las mismas que main.py.

De esta manera a nivel general:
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
