import cv2
import numpy as np

orig = cv2.imread("./objects/object3.png")
cv2.imshow("Imagen original", orig)

image = orig.copy()
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
gblur = cv2.GaussianBlur(gray, (3, 3), 0)
cv2.imshow("gblur", gblur)

# Detectar bordes en la imagen usando Canny
edges = cv2.Canny(gblur, 15, 85)
cv2.imshow("edges", edges)

# Aplicar dilatación para reforzar los bordes detectados
kernel = np.ones((3, 3), np.uint8)
new_edges = edges.copy()
new_edges = cv2.dilate(edges, kernel, iterations=2)
cv2.imshow("bigger edges", new_edges)

# Encontrar contornos a partir de los bordes
cnts, _ = cv2.findContours(new_edges.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
print(len(cnts))

# Iterar cada contorno encontrado
for i, cnt in enumerate(cnts):
    x, y, w, h = cv2.boundingRect(cnt)

    # Dibujar y encerrar cada contorno
    cv2.drawContours(image, [cnt], 0, (0, 255, 0), 2)
    cv2.rectangle(image, (x, y), (x + w, y + h), (255, 0, 255), 2)

# Visualizar el número de contornos detectados
cv2.putText(image, str(len(cnts)), (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 0, 255), 3)
cv2.imshow("Imagen salida", image)

cv2.waitKey(0)
cv2.destroyAllWindows()