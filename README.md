# Documento Tutorial Paso a Paso
### Proceso de instalación y ejecución del programa de prueba minitaller OpenCV

**Autor:** José Pablo Esquetini Fallas  
**Curso:** Taller de Sistemas Embebidos  
**Institución:** Instituto Tecnológico de Costa Rica  
**Período:** I Semestre 2026  

---

## Resumen

Este documento describe paso a paso el proceso para ejecutar un programa de capa pantalla verde, hecho con OpenCV y Python.

---

## Índice

1. [Introducción](#1-introducción)
2. [Requerimientos mínimos](#2-requerimientos-mínimos)
3. [Preparación del entorno de trabajo](#3-preparación-del-entorno-de-trabajo)
4. [Desarrollo del programa](#4-desarrollo-del-programa)
   - 4.1 [Apertura Inicial de la cámara](#41-apertura-inicial-de-la-cámara)
   - 4.2 [Captura del fondo](#42-captura-del-fondo)
   - 4.3 [Creación de la máscara](#43-creación-de-la-máscara)
   - 4.4 [Remplazo por el fondo original](#44-remplazo-por-el-fondo-original)
   - 4.5 [Efecto de Pantalla Verde](#45-efecto-de-pantalla-verde)

---

## 1. Introducción

Este tutorial presenta el procedimiento paso a paso a realizar para crear un programa que simule el comportamiento de una pantalla verde, usando OpenCV y Python.

Este programa consiste en la interpretación de datos tomados desde la webcam, donde al correr el programa se esperará 5 segundos, y se tomará una imagen inicial la cual se va a utilizar como fondo para la pantalla verde. Luego se creará una máscara del color a escoger; para este tutorial se asumirá que el color a filtrar será verde brillante como el tono de una pantalla verde utilizada en las películas. Sin embargo, el programa tiene la capacidad de alterar el color escogido, para así filtrar de la imagen distintos objetos.

Una vez elegido el color a filtrar, se utilizará OpenCV para remover del video capturado por la webcam todo lo que coincida con el color elegido. Al eliminarlo, se rellenará con la imagen tomada inicialmente, así dando la ilusión de transparencia en el video de la webcam.

---

## 2. Requerimientos mínimos

- Computadora con Linux Ubuntu/Debian. El programa puede correr en otras distribuciones, pero el tutorial se hará enfocado a la mencionada.
- Una cámara web.
- Algún objeto color verde sólido, preferiblemente un verde brillante.

---

## 3. Preparación del entorno de trabajo

Como es una buena práctica, antes de realizar cualquier descarga se debe actualizar el sistema completo de Linux.

```bash
sudo apt update
sudo apt upgrade
```

Lo primero que se debe realizar es comprobar si se tiene Python instalado, y sino se procederá a instalarlo.

```bash
# Verificar si ya está instalado
python3 --version

# Si no está instalado
sudo apt install python3 python3-pip -y
```

Ya que se tiene Python instalado, se instalarán las dependencias necesarias para correr adecuadamente OpenCV.

```bash
sudo apt install -y \
  libgl1-mesa-glx \
  libglib2.0-0 \
  libsm6 \
  libxext6 \
  libxrender-dev \
  v4l-utils
```

A partir de este punto, es muy recomendado trabajar el proyecto en un entorno virtual, para no afectar futuros proyectos.

```bash
# Instalar soporte para venv
sudo apt install python3-venv -y

# Crear y activar el entorno
python3 -m venv minitaller
source ~/minitaller/bin/activate
```

> **Nota:** El entorno creado se llama `minitaller`, este nombre se puede cambiar a cualquiera que se desee. Cada vez que se abra una nueva terminal se debe ejecutar el `source` para trabajar con las dependencias propias de este entorno.

Ya dentro del entorno virtual, se instalan las bibliotecas necesarias para el programa: OpenCV y NumPy.

```bash
pip install opencv-python numpy
```

---

## 4. Desarrollo del programa

### 4.1. Apertura Inicial de la cámara

En primer lugar, hay que importar las bibliotecas e iniciar la cámara.

```python
import cv2
import numpy as np

# Abrir la cámara
cap = cv2.VideoCapture(0)
```

Ahora hay que hacer un bucle donde se estará corriendo la lógica principal del sistema.

```python
while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("Video original", frame)

    k = cv2.waitKey(1) & 0xFF
    if k == 27:
        break

cap.release()
cv2.destroyAllWindows()
```

De momento, el bucle solamente despliega la cámara y verifica si se presiona la tecla `ESC`, con lo que cierra todas las ventanas de la aplicación.

Para correr el programa use el siguiente comando en una terminal ubicada en la carpeta donde esté el archivo de Python. Recuerde activar el ambiente antes de correr el programa.

```bash
python nombre_del_archivo.py
```

---

### 4.2. Captura del fondo

Cree las siguientes variables **antes** del bucle principal:

```python
# Variables para capturar el fondo
background = None
frame_counter = 0
frames_to_capture_background = 5
```

- `background`: almacenará la imagen capturada desde la webcam.
- `frame_counter`: contador para esperar que la cámara se estabilice.
- `frames_to_capture_background`: número de frames a esperar antes de capturar.

Ahora, **dentro del bucle**, agregue la lógica de captura del fondo después del `cv2.imshow()`:

```python
# Captura del fondo
if background is None:
    frame_counter += 1
    if frame_counter == frames_to_capture_background:
        background = frame.copy()
        cv2.imshow("background", background)
```

> **Nota:** Python usa las indentaciones como parte de la sintaxis, respete los espacios dentro del bucle principal.

---

### 4.3. Creación de la máscara

Defina el rango de color a filtrar **antes** del bucle principal. Los valores están en el espacio de colores HSV:

```python
# Rango de color a filtrar en HSV
lower_green = np.array([60, 40, 0], np.uint8)
upper_green = np.array([85, 255, 255], np.uint8)
```

> Estos valores pueden modificarse para filtrar otros colores (por ejemplo, azul o negro). Los valores no son fijos y dependerán de la iluminación y la calidad de la cámara.

Ahora, **dentro del bucle principal**, coloque el siguiente bloque `else`:

```python
else:
    # Conversión de la imagen de la cámara a HSV
    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Detección del color elegido
    green_mask = cv2.inRange(hsv_frame, lower_green, upper_green)
    kernel = np.ones((5, 5), np.uint8)
    green_mask = cv2.morphologyEx(green_mask, cv2.MORPH_CLOSE, kernel, iterations=2)
    green_mask = cv2.medianBlur(green_mask, 5)

    cv2.imshow("green_mask", green_mask)
```

Al correr el programa, se abrirá una ventana donde todo aparece negro hasta que detecta el color elegido, que se mostrará en blanco.

---

### 4.4. Remplazo por el fondo original

Con la máscara lista, se reemplaza el área detectada con el fondo capturado:

```python
background_replacement = cv2.bitwise_and(background, background, mask=green_mask)
cv2.imshow("background_replacement", background_replacement)
```

Luego se realiza el proceso inverso: filtrar el color elegido y mostrar el video en tiempo real para el resto de la imagen.

```python
# Invertimos la máscara para obtener lo que NO es el color elegido
inverse_mask = cv2.bitwise_not(green_mask)

# Parte visible del frame original (sin verde)
visible_foreground = cv2.bitwise_and(frame, frame, mask=inverse_mask)
cv2.imshow("visible_foreground", visible_foreground)
```

---

### 4.5. Efecto de Pantalla Verde

Finalmente, se combinan ambas imágenes generadas en una sola:

```python
# Combinación final
invisibility_effect = cv2.addWeighted(
    background_replacement, 1, visible_foreground, 1, 0)

# VISUALIZACIÓN
cv2.imshow("invisibility_effect", invisibility_effect)
```

Al correr este código, se podrán ver en ventanas distintas todos los pasos realizados para llegar al efecto de "Pantalla Verde". Si se desea ver únicamente el resultado final, se pueden comentar las líneas que tengan el comando `cv2.imshow()` de los pasos intermedios.
