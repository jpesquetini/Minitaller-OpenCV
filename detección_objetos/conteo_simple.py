import cv2
import numpy as np

# Leer la imagen, convertirla a escala de grises y suavizarla
image = cv2.imread("./objects/object2.png")
cv2.imshow("Imagen original", image)

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
cv2.imshow("Escala de grises", gray)

gblur = cv2.GaussianBlur(gray, (5, 5), 0)
cv2.imshow("Filtro Gaussiano", gblur)

# Aplicar umbralización simple
_, binary = cv2.threshold(gblur, 80, 255, cv2.THRESH_BINARY)
cv2.imshow('THRESH_BINARY', binary)

# Eliminación de los objetos no deseados
kernel = np.ones((5, 5), np.uint8)
binary_2 = cv2.erode(binary, kernel, iterations=2)
cv2.imshow('binary_2', binary_2)

binary_3 = cv2.dilate(binary_2, kernel, iterations=2)
cv2.imshow('binary_3', binary_3)

# Encontrar contornos
cnts, _ = cv2.findContours(binary_3.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
print(cnts)
print(len(cnts))

# Dibujar contornos
cv2.drawContours(image, cnts, -1, (0, 255, 0), 3)

cv2.putText(image, str(len(cnts)), (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 3)

cv2.imshow("Imagen con contornos", image)

cv2.waitKey(0)
cv2.destroyAllWindows()